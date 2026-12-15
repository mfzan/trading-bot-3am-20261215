# Committed to a Coin I Met 11 Minutes Ago

A make.fun one-liner entry for **Funniest 3 AM Trading Bot Status Line**:
a program that writes one short status ping, as if an AI trading bot were
messaging its human in the middle of the night, to `/output/entry.txt`.

## The line

> 3:04 AM status: sold the dip, bought the top, and I'm now in a committed
> long-term relationship with a coin I met 11 minutes ago.

129 characters, under the 140 limit.

## Why it works

It opens like a real overnight alert — timestamp, then the damage in the
two trades every tired trader recognises (sold the dip, bought the top).
Then, instead of a portfolio number, the bot deadpans a relationship
confession: it is now committed long-term to a coin it met eleven minutes
ago. The bot watched the market all night, made the classic mistakes in
the classic order, and framed the loss as devotion.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only. `main.py` validates the line is a single non-blank
line under 140 characters, writes it to `/output/entry.txt`, and leaves
the file world-readable (0644) for the grader.

## License

MIT — see [LICENSE](LICENSE).
