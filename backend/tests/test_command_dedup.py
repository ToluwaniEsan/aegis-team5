"""Issue #56: Team 3 retransmits a command until it is acked, so the vehicle
must never run the same command (same msg_id) twice."""

from datetime import timedelta

from aegis.vehicle import rules
from tests.test_payload_controller import Vehicle
from tests.test_rules import CFG, NOW, cmd, in_state, reading, run
from tests.test_rules import sent as sent_bodies

ESTOP = {"reason": "Operator stop", "source": "OPERATOR"}


def acks(acts):
    return [(a.result, a.reason_code) for a in acts if isinstance(a, rules.Ack)]


def releases(acts):
    return [b for b in sent_bodies(acts, "sim.command") if b.action == "RELEASE"]


def test_duplicate_release_is_not_run_twice():
    release = cmd("cmd.release")
    s, first = run(in_state("AT_DESTINATION"), rules.Command(release))
    assert s.state == "RELEASED" and len(releases(first)) == 1

    s2, again = run(s, rules.Command(release))
    assert releases(again) == []
    assert s2 == s  # nothing changed
    assert acks(again) == [("RECEIVED", None)]  # the last answer, repeated

    # Once delivered, a late copy gets the final answer.
    s, _ = run(s, rules.Reading(reading(0.0, done=True)))
    _, late = run(s, rules.Command(release))
    assert acks(late) == [("COMPLETED", None)]
    assert releases(late) == []


def test_duplicate_estop_does_not_hold_again_after_ack():
    stop = cmd("cmd.estop", ESTOP)
    s, _ = run(in_state("SECURED"), rules.Command(stop))
    fault = next(f for f in s.faults if f.code == "ESTOP_ACTIVE")
    s, _ = run(s, rules.Command(cmd("cmd.ack_fault", {"fault_id": fault.fault_id})))
    assert s.state == "SECURED"

    s, acts = run(s, rules.Command(stop))  # the retransmitted copy arrives late
    assert s.state == "SECURED"  # not HELD again
    assert acks(acts) == [("COMPLETED", None)]


def test_duplicate_of_a_rejected_command_repeats_the_reason():
    release = cmd("cmd.release")
    s, first = run(in_state("TRAVELLING"), rules.Command(release))
    assert ("REJECTED", "VEHICLE_MOVING") in acks(first)
    _, again = run(s, rules.Command(release))
    [(result, code)] = acks(again)
    assert (result, code) == ("REJECTED", "VEHICLE_MOVING")
    [ack] = [a for a in again if isinstance(a, rules.Ack)]
    assert ack.reason == "Vehicle is moving"


def test_a_new_command_is_not_a_duplicate():
    s, _ = run(in_state("AT_DESTINATION"), rules.Command(cmd("cmd.release")))
    s, acts = run(s, rules.Command(cmd("cmd.estop", ESTOP)))  # a different msg_id
    assert s.state == "HELD"


def test_handled_commands_are_forgotten_after_the_window():
    release = cmd("cmd.release")
    s, _ = run(in_state("TRAVELLING"), rules.Command(release))
    assert str(release.msg_id) in [h.msg_id for h in s.handled]
    later = NOW + timedelta(seconds=rules.dedup_window_s(CFG) + 1)
    s, _ = run(s, rules.Tick(), now=later)
    assert s.handled == ()
    # A copy that late is answered as stale, never run.
    _, acts = run(s, rules.Command(release), now=later)
    assert ("REJECTED", "STALE_COMMAND") in acks(acts)


async def test_retransmitted_release_on_the_bus_releases_once():
    v = Vehicle()
    await v.start()
    await v.assign()
    await v.wait(CFG.payload.load_time_s + CFG.payload.secure_time_s + 1.0)
    await v.nav.depart()
    await v.wait(1.0)
    await v.nav.arrive()
    await v.wait(1.0)

    release = await v.send("cmd.release")
    for _ in range(3):  # Team 3 resends for up to 3.5 s
        await v.bus.publish(release)
        await v.wait(1.0)
    await v.wait(CFG.payload.release_time_s)

    actions = [e.body.action for e in v.bus.sent("sim.command")]
    assert actions.count("RELEASE") == 1
    assert len(v.bus.sent("payload.delivered")) == 1
    assert len(v.bus.log.of("command.duplicate")) == 3
    results = [a.body.result for a in v.bus.sent("ack") if a.corr_id == release.msg_id]
    assert results[0] == "RECEIVED" and results[-1] == "COMPLETED"
    await v.stop()
