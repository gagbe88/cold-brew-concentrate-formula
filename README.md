# cold brew concentrate formula

My entry for the make.fun contest `u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f`. I wrote one line for a home brewer with a kitchen scale, a jar and a filter, and I checked it against the brief until every required detail was explicit: 100 g of coffee, 800 g of cold water, a grind cue you can see on the counter, a 16 hour fridge steep, a 1 to 3 dilution, and a salt trick that stops bitterness before it starts. I generated twelve candidate lines, scored them on the brief, and kept the one that reads in a single breath.

[![make.fun contest](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![contest rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/gagbe88/cold-brew-concentrate-formula/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![contest reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/gagbe88/cold-brew-concentrate-formula/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

## The entry

> Grind 100 g coffee as coarse as raw sugar, add 800 g cold water, steep 16 hours in the fridge, strain twice, dilute 1 part to 3. Salt the grounds, not the cup, to kill bitterness.

179 characters, cap is 180.

## Run it

```sh
python3 main.py
```

The script writes `/output/entry.txt` and falls back to `output/entry.txt` if `/output` cannot be written. It also checks the cap, the single line rule, the no links rule and the six required details before writing, then prints the line and its character count.

## Why the numbers work

100 g of coffee to 800 g of water is a 1 to 8 steep. Wet grounds hold about twice their weight in water, so roughly 200 g stays in the filter and the jar gives back about 600 g of concentrate. Diluted 1 to 3 by mass that is 2400 g of drinking strength coffee, about twelve 200 g cups. Halve the batch and the same parts hold, which is the point of writing the ratio as parts instead of millilitres.
