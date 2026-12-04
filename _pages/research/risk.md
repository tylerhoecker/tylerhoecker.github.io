---
permalink: /research/risk/
title: "Wildfire risk to communities"
header:
  teaser: /assets/images/research/cwi_burn_days_maps.jpg
description: "Seasonal hazard, structure exposure modeling, validation against observed fires, and prescribed-fire opportunity analysis."
---

Agencies use risk models to decide where to spend mitigation money, but few of those models have been checked against later fires. At Pyrologix and Vibrant Planet I build structure exposure and risk models and measure how well they discriminate exposed from unexposed structures in subsequent fires. The same fire-behavior and weather models can also describe fire under the conditions a manager actually faces in a given season, including when it is safe to burn on purpose.

## Testing structure exposure against later fires

We scored the Structure Exposure Score (SES), mapped for 2017 landscape conditions, against fires that burned across the western US from 2017 to 2022. Exposed structures had mean SES values 79% higher than unexposed structures. Mean per-fire AUC was 0.83 and overall AUC was 0.76. The gap between the two comes from fires that moved from wildlands into towns, where exposure is hardest to predict. Burn probability alone performed about as well as SES, so it is enough where the pattern of exposure is the question. SES is the better choice where the magnitude of exposure matters. Ember load mattered too (per-fire AUC 0.76), consistent with the role of embers in structure loss.

{% include figure image_path="/assets/images/research/ses_validation.jpg" alt="Distributions of SES for exposed and unexposed structures, and per-fire AUC plotted against mean SES" caption="SES separates exposed from unexposed structures (B), and prediction is strongest in fires with high mean exposure (C). From Hoecker et al. 2026, EarthArXiv preprint, CC BY-NC." %}

## Fire behavior for the season you're planning in

Most risk assessments simulate fire under the high-spread weather that drives the most damaging wildfires. That is the right lens for multi-year planning, but it says little about the fire a manager would see in May, or on an ordinary August afternoon. To fill that gap, we classified hourly weather from 2011 to 2023 into the 216 wind and fuel-moisture scenarios that WildEST simulates, at 120-m resolution, and weighted each scenario's simulated intensity by how often it actually occurs in each month.

{% include figure image_path="/assets/images/research/seasonal_scenario_weighting.jpg" alt="Diagram: scenario frequency weights times scenario fire intensity, summed into a scenario-weighted hazard layer" caption="Scenario-weighted hazard: the observed frequency of each weather scenario, multiplied by the fire intensity simulated under it and summed cell by cell." %}

The choice of conditions can flip the answer. For a birding viewshed, simulated fire under seasonally typical conditions produces a net benefit in every month from April through November. Under the high-spread conditions used in standard risk assessments, the same fire produces a net loss.

{% include figure image_path="/assets/images/research/seasonal_vs_high_spread.jpg" alt="Monthly distributions of net value change for a birding viewshed under seasonally typical and high-spread conditions" caption="Net value change in a birding viewshed by month, under seasonally typical conditions (left) and high-spread conditions (right). From a 2025 Association for Fire Ecology talk." %}

## When can managers burn?

Prescribed fire is limited by terrain and access, fire behavior, weather, fire danger, and crews, and each constraint binds at different times and places. Across the 3.2-million-acre Central Washington Initiative landscape, we modeled every hour from 2011 to 2023 and calibrated access and safety thresholds against about 4,900 observed prescribed burns.

Two-thirds of burnable ground (68%, 2.1 million acres) is within reach of a road, away from structures, and gentle enough to burn, and that footprint holds 87% of the area that has actually been burned. On that ground, an average location has a burn window on 211 days a year: at least 3 consecutive afternoon hours with simulated flame length of 12 ft or less. Requiring a second window the next day for mop-up leaves 182. Requiring fire danger that is low or falling leaves 126 burnable days. Fire danger is the cut that matters most. It removes 31% of the remaining days and moves the best burning from July and August into April, May, and October, which is when managers actually burn.

{% include figure image_path="/assets/images/research/cwi_burn_days.jpg" alt="Monthly burn days per location, split into burnable days with and without crews available and days lost to each filter, with a month-by-stage heatmap" caption="Burn days per location by month, 2011–2023. (A) Burnable days split by whether regional crews were free that day, with days lost to fire danger and to the mop-up requirement stacked above. (B) Days surviving each filter: 211, 182, 126, and 86 a year." %}

{% include figure image_path="/assets/images/research/cwi_burn_days_maps.jpg" alt="Maps of burn days in each location's best month at three constraint levels" caption="Burn days in each location's best month as constraints stack up: burn windows (mean 28.8), plus a next-day window (27.7), plus low or falling fire danger (19.5). Lower row zooms on the Wenatchee–Leavenworth–Entiat corridor." %}

Crews are the last constraint. 86 of the 126 burnable days (69%) fall on days when fewer than 10 Northwest crews are committed to wildfires. Spring opportunity is almost entirely free of that conflict, and in August almost none is. Weather and terrain are not what limits prescribed fire in this landscape.

{% include figure image_path="/assets/images/research/cwi_workforce.jpg" alt="Monthly opportunity days split by suppression commitment, with mean committed crews" caption="Opportunity days by month, split by Northwest suppression commitment on the same day (IMSR, 2015–2023). Spring is conflict-free, August almost fully committed, and October is the release window." %}

Thinning adds opportunity where flame length is the binding limit. Where fuels change, treatment adds about 13 burnable days a year, and it raises the wind speed at which flame length reaches 12 ft by 8.5 to 10.5 mph. Half the added hours are concentrated in about 81,000 acres.

{% include figure image_path="/assets/images/research/cwi_treatment.jpg" alt="Map of prescribed-fire hours added by thinning over existing opportunity" caption="Prescribed-fire hours added by thinning (colors) over existing opportunity under no action (grey)." %}

## Decision support

Risk models only help if people can use them to compare options. I contributed fire modeling to a cloud-based decision support system for planning wildfire risk mitigation, and to a decision model for when and where to use fire as a management tool.

## Publications

{% include pub-list.html ids="W7163695392,W7117542802,W4400014898" %}
