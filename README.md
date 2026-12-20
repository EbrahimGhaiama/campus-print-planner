# Campus Print Planner

A campus print shop can spend 120 minutes printing and 90 minutes binding. Should it take only the more profitable reports?

With these sample numbers, **15 lecture packs and 10 reports** earn Rp 165,000 after variable costs. Taking only reports would earn Rp 135,000 and leave 30 printer minutes unused.

## Try it

Use Python 3.8 or newer. There are no packages to install.

```sh
python planner.py
python planner.py --printer 150 --binder 90
python planner.py --printer 120 --binder 120
python -m unittest
```

## Model

All figures are fictional and expressed per completed order.

| Order | Printer time | Binding time | Contribution |
| --- | ---: | ---: | ---: |
| Lecture pack | 4 min | 2 min | Rp 5,000 |
| Bound report | 6 min | 6 min | Rp 9,000 |

Let x be lecture packs and y be reports. Both must be whole numbers at least zero.

- Maximize 5000x + 9000y.
- Printer limit: 4x + 6y <= 120.
- Binding limit: 2x + 6y <= 90.

The program loops through every feasible pack count. For each count, it fills the remaining time with as many reports as both machines allow. This works because each additional report adds a positive amount. In a tie it keeps the option with fewer packs.

## Which machine should get 30 extra minutes?

| Scenario | Packs | Reports | Contribution | Increase |
| --- | ---: | ---: | ---: | ---: |
| Regular shift | 15 | 10 | Rp 165,000 | - |
| More printer time | 30 | 5 | Rp 195,000 | Rp 30,000 |
| More binding time | 0 | 20 | Rp 180,000 | Rp 15,000 |

At equal extra cost, printer time wins here. Lecture packs earn more per binding minute, so the extra printer time makes a pack-heavy mix worthwhile.

This is a capacity estimate. It assumes sufficient demand and independent time budgets. It does not schedule individual orders or include setup time, overtime charges or fixed costs.

The tests compare the shortcut with a full search for all 961 pairs of time budgets from 0 to 30 minutes.
