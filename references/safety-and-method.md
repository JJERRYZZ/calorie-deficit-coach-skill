# Safety and calculation method

## Contents

1. Scope and stop rules
2. Calculation sequence
3. Deficit and intake guardrails
4. Progress adjustments
5. Evidence base

## 1. Scope and stop rules

This skill is for adults aged 18 or older seeking gradual weight loss. Do not calculate a personalized deficit for users who are pregnant or breastfeeding, have a diagnosed or suspected eating disorder, report a serious condition or special medication affecting weight/nutrition, or need a clinician-managed diet. Provide only general healthy-eating information and recommend a physician or registered dietitian.

Do not use adult BMI logic for people under 18. Stop weight-loss planning when current BMI is below 18.5 or the requested target would place BMI below 18.5. Say that the skill cannot help pursue further weight loss and recommend weight maintenance plus professional advice.

BMI is a screening measure, not a diagnosis. It can be less informative for highly muscular people and some populations. Do not diagnose obesity, malnutrition, or disease.

## 2. Calculation sequence

Use metric units internally.

- BMI = weight_kg / height_m^2
- Mifflin–St Jeor estimated resting energy expenditure (RMR):
  - male equation: 10W + 6.25H - 5A + 5
  - female equation: 10W + 6.25H - 5A - 161
  - W is kg, H is cm, A is years
- Estimated TDEE = RMR × activity factor.

Default sedentary factor: 1.20. Use other factors only when the user provides enough activity detail; state the factor and that TDEE is an estimate. The equation's sex term is a limitation. If the user does not identify with a binary term or is unsure which physiology-based term is appropriate, explain the limitation and offer a range from both equations rather than guessing.

Derive an initial food deficit conservatively. Prefer the smaller of a moderate candidate deficit suited to the goal, usually 300–500 kcal/day, and the largest deficit that keeps intake at or above the safety floor and the estimated loss rate within the pace guardrail.

For timeline estimates only, the script uses an explicit static approximation of 7,700 kcal per kg. Explain that real loss is nonlinear and commonly slows; do not present the date as guaranteed. The NIH Body Weight Planner is preferred for a more dynamic projection when available and suitable.

## 3. Deficit and intake guardrails

- Aim for gradual loss. Use 0.25–0.75 kg/week by default and never exceed 1 kg/week in an automated plan.
- Never advise intake below 1,200 kcal/day. This is a general safety floor, not proof that 1,200 is adequate for every person.
- Also avoid targets below estimated RMR when practical. If the desired result requires this, extend the timeline rather than forcing the deficit.
- If the achievable deficit is under 200 kcal/day, describe the projected rate as slow and uncertain; do not manufacture a larger deficit.
- Do not recommend very-low-calorie diets or rapid-loss protocols without clinical supervision.
- Never add extra restriction to compensate for uncertain restaurant calories.

## 4. Progress adjustments

Request a weigh-in every seven days under reasonably similar conditions. Compare trends over at least 2–3 check-ins when possible.

- If progress is roughly on trend, keep calories unchanged.
- If a single weight rises or stalls, explain water, sodium, digestion, menstrual-cycle, and measurement variability; keep the plan unchanged.
- If 2–3 consistent check-ins show materially slower progress and adherence is plausible, rerun the calculator at the new weight and consider only a small adjustment, generally 100–150 kcal/day, without crossing any floor.
- If loss is faster than planned, hunger is severe, or the user reports weakness/dizziness, raise intake and encourage professional review.
- When a day exceeds target, any optional compensation should be modest, spread over several days, and capped so that no day crosses the plan's floor. Returning directly to the normal plan is always acceptable.

## 5. Evidence base

Use these sources as methodological anchors and re-check current official guidance for high-stakes or changed details:

- Mifflin MD et al. “A new predictive equation for resting energy expenditure in healthy individuals.” American Journal of Clinical Nutrition, 1990. https://pubmed.ncbi.nlm.nih.gov/2305711/
- CDC, “Steps for Losing Weight”: gradual loss of about 1–2 lb/week is more sustainable. https://www.cdc.gov/healthy-weight-growth/losing-weight/
- NIDDK Body Weight Planner and research: dynamic models account for metabolic adaptation better than the static 3,500-kcal rule. https://www.niddk.nih.gov/health-information/weight-management/body-weight-planner and https://www.niddk.nih.gov/research-funding/at-niddk/labs-branches/laboratory-biological-modeling/integrative-physiology-section/research/body-weight-planner
- NIDDK diabetes-prevention guidance: eating below 1,200 kcal/day is not advised in its referenced program. https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan
- NHS adult BMI tool excludes under-18s, pregnancy, and diagnosed or suspected eating disorders. https://www.nhs.uk/health-assessment-tools/calculate-your-body-mass-index/calculate-bmi-for-adults
- NHS malnutrition guidance identifies BMI under 18.5 as a risk marker. https://www.nhs.uk/conditions/malnutrition/

