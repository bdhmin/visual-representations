I've made a report page at `out/index.html`, with charts that work on both desktop and phone. You were right that the EV is the main driver of the higher bills, but price increases are a quarter of it. There's also a problem with the time-of-use assumption.

**What's driving the bills**
- Bills went from **$2,013 in 2023 to $3,293 in 2024**, up $1,280 (+64%).
- **EV charging: +$981**, about three-quarters of the increase.
- **Higher prices: +$337.** The rate went from $0.24 to $0.26/kWh in January 2024 and to $0.31 in July, 29% above 2023. Without the EV, 2024 would still have cost about $300 more.
- **The rest of the house: −$38.** It used 2% less than in 2023. Heating was almost identical (1,313 vs 1,312 kWh) and the weather was similar, so nothing else is creeping up.

**The time-of-use problem**
Every bill in the file equals total kWh × that month's single rate + $12.50, to the cent, in all 24 months. When you charge makes no difference to these bills: 79% of charging at peak in March and 62% in September follow the same formula. So either you're actually on a flat-rate plan, or the bill figures in the file don't reflect real time-of-use pricing. **Check one real bill** for separate peak and off-peak lines and prices.

**Where to cut, in order**
1. **Confirm your plan.** It's free, and it decides whether step 2 saves anything.
2. **Schedule EV charging for off-peak hours: about $380/yr.** About 70% of charging currently happens at peak. If off-peak really is half the peak price, moving most of it overnight saves this much at no cost and with no less driving. If you're on a flat plan, ask your utility about a time-of-use or EV rate. Without hourly data, I can't tell whether switching the whole house would come out ahead.
3. **Water heater.** It costs about $630/yr, more than heating. Lowering the setpoint to 120°F saves roughly $30–60/yr. A heat-pump water heater would save roughly $400/yr if your current one is a standard electric tank, and makes most sense when the tank needs replacing anyway.
4. **Always-on devices: about $50–100/yr.** "Other" costs about $860/yr and holds steady month to month, which suggests devices running all the time.
5. Heating, cooling, laundry and the fridge are small levers and didn't cause the increase.

At $0.31/kWh, a full year with the EV comes to about **$3,770**.

**Assumptions**
- The $12.50 in every bill is a fixed monthly charge.
- Off-peak savings assume your description: off-peak at half the peak price, with peak at the listed $0.31.
- I split the increase by pricing the EV at the rate charged each month. Pricing it at the old $0.24 instead would move about $170 from the EV to the price increase; the EV is still the bigger driver either way.
- The data ends December 2024, so I assumed $0.31 is still your rate.
- The water heater and always-on savings are typical figures, not from your data, since the file doesn't say what equipment you have.
- The page also notes that 4,060 kWh a year is about 12,000 miles of driving. If the EV replaced a 30 mpg car, that's roughly $1,400/yr of gas you no longer buy (assuming $3.50/gal and ~3 miles per kWh).

I checked the page in a headless browser at desktop and phone widths: no layout overflow and no script errors. After that I made one small change to how the rate appears in a chart tooltip, and I couldn't re-render the page after it.
