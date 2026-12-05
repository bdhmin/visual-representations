**The EV is the main driver, but not the only one. Your 2024 bills were $1,280 (64%) higher than 2023: charging the EV cost $981, and a price rise from $0.24 to $0.31 per kWh added $337 on everything else. The rest of the house actually used 2% less.** The page is at `out/index.html`.

**The page has two sections:**
- **What drove the bills:** each month's bill from Jan 2023 to Dec 2024, split into three parts: the rest of the house at the 2023 price, the extra from the price rise, and EV charging. Tap a month to see its full breakdown, with use by appliance, outdoor temperature, EV peak share and the same month a year earlier.
- **Where to cut:** what each appliance would cost over a full year at $0.31/kWh, ranked. A slider sets how much EV charging still happens at peak, and the savings update as you move it. Tap an appliance to see what drives it and what you could do.

**Also in the data:**
- **Your bills don't show time-of-use pricing.** In all 24 months, the bill equals total kWh × one rate + $12.50, to the cent. So in these numbers, a kWh at peak cost the same as one at night. Check a recent bill for separate peak and off-peak lines.
  - If they're there: about 70% of your EV charging happens at peak, and moving it all off-peak would save about **$440 a year**. That's the biggest lever in the data.
  - If they're not: charging at night saves nothing until you're actually billed by time of day, so ask your utility about a time-of-use or EV plan.
- **The price rise alone mattered.** Even without the EV, July–December 2024 bills would have been 26% higher than a year earlier.
- **Weather didn't cause the jump.** Heating follows the cold closely (r = 0.99) and used the same kWh in both years. December 2024, your highest bill at $381, was the one exception: it was colder than the December before. The "everything else" category ($860 a year) is the biggest cost after the EV and stays steady all year, so devices left on are worth checking.

**Assumptions:**
- The $12.50 is a fixed monthly charge. I worked it out from the bills; it isn't a column in your file.
- For the savings, $0.31 is the peak price and off-peak is half that.
- The full-year costs reuse 2024's use, with the EV's 10 months scaled up to 12.
- The water heater and laundry savings are upper limits, because the data doesn't record when they run.

**Checked:** 42 controls at desktop and phone widths, in light and dark mode, with no failures. I recomputed the headline figures ($1,280, $981, $337), the $440 saving and the $98-a-month EV cost from the CSV, and they match the page. I also checked that the split adds up exactly to each bill, and that the refrigerator stays flat (44–57 kWh a month) as it should.
