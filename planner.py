"""Find the most profitable mix of two campus print jobs."""
import argparse


def plan(print_minutes, binding_minutes):
    best_profit = 0
    best_jobs = (0, 0)
    max_notes = min(print_minutes // 4, binding_minutes // 2)
    for notes in range(max_notes + 1):
        # For a fixed number of notes, every extra report adds profit.
        by_printer = (print_minutes - 4 * notes) // 6
        by_binder = (binding_minutes - 2 * notes) // 6
        reports = min(by_printer, by_binder)
        profit = 5000 * notes + 9000 * reports
        if profit > best_profit:
            best_profit = profit
            best_jobs = (notes, reports)
    return (*best_jobs, best_profit)


def minutes(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("Minutes must be non-negative.")
    return number


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--printer", type=minutes, default=120, help="printer minutes")
    parser.add_argument("--binder", type=minutes, default=90, help="binding minutes")
    args = parser.parse_args()
    notes, reports, profit = plan(args.printer, args.binder)
    print(f"Lecture packs: {notes} | Bound reports: {reports}")
    print(f"Contribution: Rp {profit:,}")
    print(f"Unused printer minutes: {args.printer - 4 * notes - 6 * reports}")
    print(f"Unused binding minutes: {args.binder - 2 * notes - 6 * reports}")
