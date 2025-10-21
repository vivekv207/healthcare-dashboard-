# Repair & Reliability Metrics - Complete Guide

## 📋 Table of Contents
1. [Overview](#overview)
2. [Equipment In-Repair Rate (Gauge Bar)](#1-equipment-in-repair-rate-gauge-bar)
3. [Repair Status Overview (Doughnut Chart)](#2-repair-status-overview-doughnut-chart)
4. [Repeat Repairs Focus Card](#3-repeat-repairs-focus-card)
5. [How to Use These Metrics Together](#how-to-use-these-metrics-together)
6. [Real-World Examples](#real-world-examples)
7. [Troubleshooting Guide](#troubleshooting-guide)

---

## Overview

### What Are Repair & Reliability Metrics?

These metrics help you understand:
- **How many** of your assets are broken right now
- **How reliable** your equipment is
- **Which assets** keep breaking repeatedly
- **Whether** you need to replace equipment or improve maintenance

### Why Do They Matter?

- **Patient Safety**: Broken equipment can't be used for patient care
- **Operational Capacity**: More repairs = fewer available assets
- **Cost Management**: Frequent repairs are expensive
- **Equipment Planning**: Identifies assets that need replacement

### The Three-Part System

The dashboard shows repair metrics in **three connected visualizations**:

1. **Top Gauge Bar**: Overall repair rate with color-coded health status
2. **Left Chart**: Breakdown of operational vs. repair status
3. **Right Card**: Focus on repeat repairs (problem equipment)

---

## 1. Equipment In-Repair Rate (Gauge Bar)

### What You See

```
┌─────────────────────────────────────────────────────────────┐
│  Equipment In-Repair Rate                              5.2%  │
│  Current snapshot • Lower is better                          │
│  ▓▓▓▓▓▓▓▓▓▓▓▓░░░░░░░░░░░░░░░░░░░░░░░░░  5.2% In Repair     │
│  0% (Excellent)    4%        8%        12%+ (Critical)       │
└─────────────────────────────────────────────────────────────┘
```

### What It Measures

**Simple Definition**: What percentage of your total assets are currently being repaired?

**Formula**: 
```
In-Repair Rate = (Number of assets in repair / Total assets) × 100
```

**Example**:
- Hospital has 1,000 assets total
- 52 assets are currently being repaired
- In-Repair Rate = (52 / 1,000) × 100 = **5.2%**

### Time Period

- **Current Snapshot**: This is real-time data
- Shows how many assets are broken **right now**
- Updates whenever repair status changes

### Color-Coded Meaning

The bar color changes automatically based on the rate:

#### 🟢 Green (0-4%) - **EXCELLENT**
- **What it means**: Your fleet is healthy
- **Typical situation**: Normal wear and tear only
- **Action**: Keep doing what you're doing
- **Example**: "Out of 1,000 assets, only 30 are in repair"

#### 🔵 Blue (4-6%) - **GOOD**
- **What it means**: Acceptable repair volume
- **Typical situation**: Slightly higher than ideal, but manageable
- **Action**: Monitor trends, no immediate concern
- **Example**: "50 assets in repair - a bit high but okay"

#### 🟠 Orange (6-8%) - **ACCEPTABLE**
- **What it means**: Getting into warning territory
- **Typical situation**: Aging equipment or increased usage
- **Action**: Start investigating root causes
- **Example**: "70 assets in repair - need to watch this"

#### 🔴 Red (8%+) - **CRITICAL**
- **What it means**: Major reliability problem
- **Typical situation**: Equipment failures are impacting operations
- **Action**: Immediate intervention required
- **Example**: "100+ assets in repair - urgent action needed!"

### Benchmark Scale

The scale below the bar shows you where you stand:

```
|-------|-------|-------|-------|
0%      4%      8%      12%+
Excellent Good  Warn   Critical
```

### Why "Lower is Better"

- **More available assets** = Better patient care
- **Lower repair costs** = Better budget management
- **Higher reliability** = More predictable operations

---

## 2. Repair Status Overview (Doughnut Chart)

### What You See

```
        ┌─────────────────────────┐
        │  📉 Repair Status       │
        │     Overview            │
        │                         │
        │      ●●●●●●●            │
        │    ●         ●          │
        │   ●           ●         │
        │   ●           ●         │
        │    ●         ●          │
        │      ●●●●●●●            │
        │                         │
        │ ■ Operational: 920 (92%)│
        │ ■ First-Time: 40 (4%)   │
        │ ■ Repeat: 40 (4%)       │
        └─────────────────────────┘
```

### What It Measures

This chart breaks down your entire asset fleet into **three categories**:

#### 🟢 Operational (Green Segment)
- **What it is**: Assets that are working properly
- **Not in repair** or preventive maintenance
- **Ready to use** for patient care
- **Target**: Should be >90% of your fleet

**Example**: "920 assets are operational and available"

#### 🟠 First-Time Repairs (Orange Segment)
- **What it is**: Assets being repaired for the **first time** in 90 days
- **Normal situation**: Equipment wears out, needs occasional repair
- **Expected range**: 5-10% is normal
- **Not concerning** unless percentage is too high

**Example**: "40 assets are getting their first repair in 3 months - normal maintenance"

#### 🔴 Repeat Repairs (Red Segment)
- **What it is**: Assets repaired **2 or more times** within 90 days
- **Problem indicator**: Same equipment breaking repeatedly
- **Warning sign**: <2% is good, >2% needs attention
- **Action needed**: Investigate these specific assets

**Example**: "40 assets have been repaired multiple times - potential problem assets"

### How to Read It

1. **Look at Green First**: This should be the biggest slice (>90%)
2. **Check Orange**: Some first-time repairs are normal (5-10%)
3. **Focus on Red**: This is your problem area - should be minimal

### What's Good vs. Bad

| Segment | Good | Acceptable | Bad |
|---------|------|------------|-----|
| Operational | >90% | 85-90% | <85% |
| First-Time | 5-10% | 10-12% | >12% |
| Repeat | <2% | 2-3% | >3% |

### Why This Matters

**Operational Percentage**:
- Directly impacts patient care capacity
- Higher = More equipment available
- Lower = Need to rent/borrow equipment

**First-Time Repairs**:
- Normal equipment maintenance
- Too high might indicate aging fleet
- Monitor trend over time

**Repeat Repairs**:
- **Most important metric** for reliability
- Indicates problem assets
- May need replacement, not just repair

---

## 3. Repeat Repairs Focus Card

### What You See

```
┌─────────────────────────────────────────────┐
│  🔄 Repeat Repairs (90 Days)                │
│                                             │
│              40                             │
│    Assets with Multiple Repairs            │
│                                             │
│             4.0%                            │
│         of total assets                     │
│                                             │
│  ─────────────────────────────────────      │
│  Reliability: ⚠ Fair   Action: Review      │
└─────────────────────────────────────────────┘
```

### What It Measures

**Simple Definition**: How many assets have been repaired 2 or more times in the last 90 days?

**Why 90 Days?**
- Short enough to identify current problems
- Long enough to see patterns
- Industry standard timeframe

### The Big Number (Top)

**What it shows**: Count of problem assets
- **40** = Forty specific pieces of equipment
- These need individual attention
- Can identify them in your system

### The Percentage (Middle)

**What it shows**: Proportion of total fleet
- **4.0%** = 4% of all assets are repeat repairs
- Helps compare hospitals of different sizes
- Shows severity of the problem

### Smart Indicators (Bottom)

The card automatically calculates two indicators:

#### Reliability Status

This tells you the **overall health** of your equipment:

| Status | Icon | Percentage | Meaning |
|--------|------|------------|---------|
| Good | ✓ | <1% | Excellent reliability |
| Fair | ⚠ | 1-2% | Some concerns |
| Poor | ❌ | >2% | Major reliability issues |

**Example Interpretation**:
- **✓ Good**: "Only 8 assets out of 1,000 are repeat repairs - fleet is reliable"
- **⚠ Fair**: "20 assets having repeat issues - monitor closely"
- **❌ Poor**: "40+ assets constantly breaking - action required"

#### Action Needed

This tells you **what to do**:

| Action | When | What It Means |
|--------|------|---------------|
| Monitor | <1% | Just keep watching, no action needed |
| Review | 1-2% | Investigate causes this month |
| Urgent | >2% | Drop everything, fix this now |

### Why Repeat Repairs Are Critical

#### 1. **Equipment Reliability Problems**
- Same asset breaking multiple times
- Either poor quality or misused
- May need replacement, not repair

#### 2. **Incomplete Repairs**
- Previous repair didn't fix the root cause
- Technician missed the real problem
- May need better diagnostics

#### 3. **Assets Approaching End-of-Life**
- Old equipment failing frequently
- Time to plan for replacement
- Repair costs exceeding asset value

#### 4. **Training Issues**
- Staff not using equipment correctly
- Improper handling causing damage
- Need user training

#### 5. **Higher Total Cost of Ownership**
- Multiple repair bills add up
- Downtime impacts operations
- May be cheaper to replace

#### 6. **Reduced Patient Care Reliability**
- Can't depend on these assets
- Need backup equipment ready
- Impacts care delivery

---

## How to Use These Metrics Together

### The Complete Picture

All three visualizations work together to tell you:

1. **Gauge Bar** → "How bad is the problem overall?"
2. **Doughnut Chart** → "Where are the problems coming from?"
3. **Focus Card** → "Which specific assets need attention?"

### Decision-Making Workflow

#### Step 1: Check the Gauge Color

```
🟢 Green? → You're good, just monitor
🔵 Blue? → Watch the trend this month
🟠 Orange? → Investigate what's happening
🔴 Red? → Emergency meeting needed
```

#### Step 2: Look at the Doughnut Chart

**If Operational is Low (<85%)**:
- Too many assets in repair
- May need to rent temporary equipment
- Impacts patient care capacity

**If First-Time is High (>12%)**:
- Aging fleet issue
- Normal repairs increasing
- May need replacement planning

**If Repeat is High (>3%)**:
- Specific problem assets
- Need targeted action
- See the Focus Card →

#### Step 3: Use the Focus Card for Action

**If "Monitor"**:
- Check report monthly
- Document which assets
- Watch for trends

**If "Review"**:
- Pull repair records for repeat assets
- Meet with technicians this month
- Identify root causes
- Consider replacement planning

**If "Urgent"**:
- Immediate action meeting
- Get list of all repeat repair assets
- Decide: Fix permanently or replace?
- May need emergency budget approval

---

## Real-World Examples

### Example 1: Healthy Hospital 🟢

**Scenario**: Community Hospital with 800 assets

**Metrics**:
- In-Repair Rate: **3.5%** (Green)
- Operational: 765 assets (95.6%)
- First-Time Repairs: 28 assets (3.5%)
- Repeat Repairs: 7 assets (0.9%)
- Reliability: **✓ Good**
- Action: **Monitor**

**Interpretation**:
- Only 28 assets in repair right now
- All are first-time repairs - normal wear
- Only 7 assets have repeat issues (less than 1%)
- Fleet is very healthy

**What to Do**:
- Keep current maintenance schedule
- Continue monthly monitoring
- Document the 7 repeat assets for next month
- No immediate action needed

---

### Example 2: Warning Signs 🟠

**Scenario**: Regional Hospital with 1,200 assets

**Metrics**:
- In-Repair Rate: **7.2%** (Orange)
- Operational: 1,030 assets (85.8%)
- First-Time Repairs: 120 assets (10%)
- Repeat Repairs: 50 assets (4.2%)
- Reliability: **❌ Poor**
- Action: **Urgent**

**Interpretation**:
- 86 assets in repair - higher than normal
- 50 assets are repeat repairs - big problem
- 4.2% repeat rate is too high
- Fleet reliability is declining

**What to Do**:
1. **This Week**: Get list of all 50 repeat repair assets
2. **Immediate**: Review repair records for patterns
3. **Meeting**: Biomedical engineering + operations
4. **Decisions**: 
   - Which assets to replace immediately?
   - Which need different repair approach?
   - Any training issues causing damage?
5. **Budget**: May need emergency replacement funds

---

### Example 3: Critical Situation 🔴

**Scenario**: Teaching Hospital with 2,000 assets

**Metrics**:
- In-Repair Rate: **11.5%** (Red)
- Operational: 1,670 assets (83.5%)
- First-Time Repairs: 140 assets (7%)
- Repeat Repairs: 190 assets (9.5%)
- Reliability: **❌ Poor**
- Action: **Urgent**

**Interpretation**:
- 230 assets in repair - critically high
- 190 assets are repeat repairs - crisis level
- 9.5% repeat rate is extremely high
- Major reliability crisis

**What to Do**:
1. **Emergency Meeting**: CEO, CFO, Operations, BioMed
2. **Immediate Actions**:
   - Rent temporary equipment to maintain capacity
   - Get full list of 190 problem assets
   - Categorize by department impact
3. **Root Cause Analysis**:
   - Asset age distribution (old fleet?)
   - Repair quality issues?
   - Usage problems (training needed?)
   - Maintenance schedule adequate?
4. **Strategic Decisions**:
   - Emergency capital budget for replacements
   - Change repair vendor/process?
   - Staff training program?
   - Fleet modernization plan?
5. **Timeline**: 30-day action plan required

---

## Troubleshooting Guide

### Problem: In-Repair Rate is Red (>8%)

**Possible Causes**:
1. Aging equipment fleet (check Age Distribution chart)
2. Inadequate preventive maintenance (check PM Compliance)
3. Staff misusing equipment (training issue)
4. Poor repair quality (vendor problem)
5. Heavy usage period (seasonal?)

**Investigation Steps**:
1. Run report: How old are the assets in repair?
2. Check: Is PM compliance low? (Missed maintenance causing failures?)
3. Compare: Is this higher than last month? (Trend or spike?)
4. Review: Which departments have most repairs? (Training issue?)
5. Analyze: Are same vendors repairing repeatedly? (Quality issue?)

**Solutions**:
- **If old fleet**: Accelerate replacement program
- **If PM low**: Increase maintenance frequency
- **If training**: Implement user training program
- **If vendor**: Consider changing repair provider
- **If seasonal**: Plan for surge capacity

---

### Problem: High First-Time Repairs (>12%)

**Possible Causes**:
1. Normal aging of fleet (equipment reaching 5-7 years)
2. Increased patient volume (more usage = more wear)
3. New equipment types with learning curve
4. Inadequate preventive maintenance

**Investigation Steps**:
1. Compare to last quarter - increasing trend?
2. Check average age of repaired assets
3. Review PM compliance - skipping maintenance?
4. Check patient volume - increased usage?

**Solutions**:
- **If aging**: This is normal, but plan replacements
- **If volume**: May need more assets or better rotation
- **If PM low**: Increase PM frequency to prevent failures
- **If new equipment**: Provide better user training

---

### Problem: High Repeat Repairs (>3%)

**Possible Causes**:
1. Specific problem assets (chronic failures)
2. Inadequate repairs (not fixing root cause)
3. Mis-diagnosed problems (wrong repair)
4. Assets past end-of-life (unrepairable)
5. User error after repair (training issue)

**Investigation Steps**:
1. **Get the list**: Which specific 40 assets?
2. **Check history**: What was repaired each time?
3. **Interview techs**: Why multiple repairs?
4. **Check age**: Are these old assets?
5. **Review cost**: What's total repair cost vs. replacement?

**Solutions - By Asset**:
For each repeat repair asset, decide:

| If... | Then... |
|-------|---------|
| Repair cost > 50% of replacement | Replace asset |
| Asset > 10 years old | Replace asset |
| Same part failing repeatedly | Engineering review needed |
| Different parts each time | Asset at end-of-life, replace |
| User error suspected | Training required |
| Repair vendor issue | Change vendor or in-house |

---

### Problem: Reliability Status is "Poor"

**This Means**:
- More than 2% of fleet has repeat repairs
- Equipment is unreliable
- Impacting patient care

**Immediate Actions** (Within 1 Week):
1. Pull repair records for all repeat assets
2. Calculate total repair costs vs. replacement costs
3. Identify critical care equipment in repeat category
4. Create priority replacement list
5. Get emergency capital approval if needed

**Short-Term Actions** (Within 1 Month):
1. Replace critical care equipment first
2. Implement enhanced PM for aging assets
3. Review and improve repair quality process
4. Provide staff training if user error detected
5. Adjust asset rotation strategy

**Long-Term Actions** (Within 6 Months):
1. Comprehensive fleet modernization plan
2. Improve PM program effectiveness
3. Implement better asset tracking
4. Consider preventive replacement (before failure)
5. Review warranties and service contracts

---

## Quick Reference Guide

### Color Meanings

| Color | In-Repair Rate | What to Do |
|-------|----------------|------------|
| 🟢 Green | 0-4% | Keep doing what you're doing |
| 🔵 Blue | 4-6% | Monitor trend, no action yet |
| 🟠 Orange | 6-8% | Investigate causes this month |
| 🔴 Red | 8%+ | Emergency action required |

### Reliability Status Guide

| Status | Repeat % | Urgency | Timeline |
|--------|----------|---------|----------|
| ✓ Good | <1% | Low | Monthly review |
| ⚠ Fair | 1-2% | Medium | Investigate this month |
| ❌ Poor | >2% | High | Action this week |

### When to Replace vs. Repair

**Replace If**:
- ✓ Asset has been repaired 3+ times in 90 days
- ✓ Total repair cost > 50% of replacement cost
- ✓ Asset is >10 years old
- ✓ Critical care equipment with reliability issues
- ✓ Parts no longer available
- ✓ Technology is obsolete

**Continue Repairing If**:
- ✓ First or second repair only
- ✓ Simple, inexpensive fix
- ✓ Asset is <5 years old
- ✓ Under warranty
- ✓ Parts readily available
- ✓ Not critical care equipment

---

## Summary

### The Three Key Questions

1. **Gauge Bar**: "How big is the problem?" (0-4% = OK, >8% = Crisis)
2. **Doughnut Chart**: "What's causing it?" (Operational vs. First-Time vs. Repeat)
3. **Focus Card**: "What do I do?" (Monitor vs. Review vs. Urgent)

### The One Number to Watch

**Repeat Repairs Percentage** is the most important reliability indicator:
- <1% = Excellent fleet reliability
- 1-2% = Watch closely
- >2% = Take action immediately

### Remember

- **Lower is always better** for repair metrics
- **Green is good**, red is bad
- **Focus on repeat repairs** - they're your problem assets
- **Act on "Urgent"** within days, not weeks
- **Document everything** for trend analysis

---

## Need Help?

If you see red indicators:
1. Don't panic - but do act quickly
2. Get the repair data exported
3. Meet with your biomedical team
4. Review this guide's troubleshooting section
5. Make data-driven decisions

**Remember**: These metrics exist to help you make better decisions about equipment reliability and patient care capacity!

