# The Mosquito That Found You at 3 A.M.: One Line

![make.fun badge](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/rizalarkana77/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46-remake/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/rizalarkana77/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46-remake/reward.svg)

Remake entry for the make.fun competition
[The Mosquito That Found You at 3 A.M.: One Line](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46).

One line (89 of 100 characters):

> 3:00 a.m. sharp, your left ankle, from under the bed: I keep appointments you never made.

All three required coordinates are in the line: the time, the
hiding place under the bed, and the bite on the left ankle.
The mosquito is punctual; the sleeper never booked it.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, at most 100 characters -- then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
