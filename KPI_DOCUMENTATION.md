# Healthcare Dashboard - KPI Documentation

## Overview
This document provides a comprehensive explanation of all Key Performance Indicators (KPIs) used throughout the Healthcare Asset Management Dashboard. Each KPI is designed to provide actionable insights into hospital operations, asset management, and maintenance performance.

**Last Updated**: October 2025 (Post-Visual Enhancement Update)  
**Dashboard Version**: 2.0 - Enhanced Visual Analytics

---

## 📊 Executive Dashboard KPIs

### 1. **Hospital Count**
- **What it measures**: Total number of distinct hospitals/facilities in the system
- **Purpose**: Provides a high-level view of the organization's size and scope
- **Data Source**: Unique count from facility/hospital column in uploaded Excel data
- **Why it matters**: Helps executives understand the scale of operations and resource distribution

### 2. **Total Assets**
- **What it measures**: Total number of medical equipment and assets being tracked
- **Purpose**: Overall inventory size across all facilities
- **Data Source**: Total row count in the uploaded Excel data
- **Why it matters**: Indicates the complexity of asset management operations and investment scale

### 3. **Owning Departments**
- **What it measures**: Number of distinct departments that own/manage assets
- **Purpose**: Shows organizational complexity and interdepartmental coordination needs
- **Data Source**: Unique count from department column
- **Why it matters**: Helps in resource allocation and understanding organizational structure

### 4. **Owned Asset Value**
- **What it measures**: Total dollar value of assets owned (not leased)
- **Purpose**: Financial tracking of owned capital equipment
- **Status**: Currently placeholder - to be calculated based on asset prices
- **Why it matters**: Critical for financial reporting, insurance, and capital planning

### 5. **Owned Assets (Count)**
- **What it measures**: Number of assets that are owned by the organization
- **Purpose**: Tracks ownership vs. leasing strategy
- **Data Source**: Count of assets where ownership status = "Owned"
- **Why it matters**: Impacts capital planning, maintenance responsibility, and long-term cost analysis

### 6. **Leased Assets (Count)**
- **What it measures**: Number of assets that are leased/rented
- **Purpose**: Tracks operational expenses vs. capital expenditures
- **Data Source**: Count of assets where ownership status ≠ "Owned"
- **Why it matters**: Important for lease renewal planning, contract management, and OpEx budgeting

---

## 🏥 Hospital-Specific Dashboard KPIs

### Basic Hospital Metrics (Top Cards)

#### **Total Assets**
- **What it measures**: Total number of assets in a specific hospital
- **Purpose**: Shows the size and equipment density of each facility
- **Why it matters**: Larger hospitals need more maintenance resources and have higher operational complexity

#### **Total Beds** 🛏️
- **What it measures**: Hospital bed capacity
- **Calculation**: Dummy data based on assets-per-bed ratio (4.5-7.5 assets per bed)
- **Range**: 50-1000 beds
- **Purpose**: Indicates hospital size and patient care capacity
- **Why it matters**: 
  - Helps calculate assets-per-bed ratio for efficiency analysis
  - Indicates resource requirements and operational scale
  - Critical metric for Joint Commission and CMS reporting

#### **PM Due** 🔧
- **What it measures**: Number of assets currently due for Preventive Maintenance
- **Time Period Badge**: "Currently Due or Overdue" (displayed on card)
- **Calculation**: 15-30% of total assets (dummy data based on realistic proportions)
- **Purpose**: Immediate action items for maintenance team
- **Why it matters**: Overdue PM can lead to equipment failure and patient safety issues

#### **Owned Assets (%)**
- **What it measures**: Percentage of total assets that are owned (not leased)
- **Calculation**: (Owned Assets / Total Assets) × 100
- **Purpose**: Indicates capital investment strategy for the facility
- **Typical Range**: 60-90% (higher indicates more capital-intensive model)

#### **Leased Assets (%)**
- **What it measures**: Percentage of total assets that are leased/rented
- **Calculation**: (Leased Assets / Total Assets) × 100
- **Purpose**: Shows reliance on operational leasing for flexibility
- **Typical Range**: 10-40% (higher indicates more flexible, lower-capital approach)

#### **Average Asset Value ($)**
- **What it measures**: Average dollar value per asset in the hospital
- **Calculation**: Sum of all asset prices / Total number of assets
- **Purpose**: Indicates the sophistication and cost of equipment
- **Why it matters**: Higher-value assets require specialized maintenance and better tracking
- **Display**: Shown in actual dollars (e.g., $45,234.56)

#### **Total Asset Value ($M)**
- **What it measures**: Total value of all assets in millions of dollars
- **Calculation**: Sum of all asset prices / 1,000,000
- **Purpose**: Overall capital investment in the facility
- **Why it matters**: Critical for insurance coverage, financial reporting, and ROI analysis
- **Display**: Shown in millions (e.g., $12.5M)

#### **Departments Covered (#)**
- **What it measures**: Number of unique departments within the hospital
- **Purpose**: Organizational complexity and coordination requirements
- **Why it matters**: More departments mean more stakeholders and coordination needs

#### **Zones (#)**
- **What it measures**: Number of distinct physical zones/locations in the hospital
- **Purpose**: Geographic distribution of assets for tracking and logistics
- **Why it matters**: More zones increase complexity of asset retrieval and maintenance routing

---

## 🔋 Asset Battery Bar (Hospital Dashboard)

Visual representation of asset status distribution in real-time, displayed to the right of the hospital dropdown.

### **Owned Assets Segment**
- **Color**: Blue
- **What it shows**: Percentage of total assets that are owned
- **Purpose**: Quick visual of ownership structure

### **Leased Assets Segment**
- **Color**: Orange
- **What it shows**: Percentage of total assets that are leased
- **Purpose**: Visual indicator of lease dependency

### **Assets in Repair Segment**
- **Color**: Red
- **What it shows**: Percentage of assets currently being repaired
- **Time Period**: Current status (real-time snapshot)
- **Why it matters**: High repair rates indicate reliability issues or aging equipment

### **PM Due Segment**
- **Color**: Yellow/Amber
- **What it shows**: Percentage of assets due for preventive maintenance
- **Time Period**: Currently due (based on maintenance schedules)
- **Why it matters**: Indicates maintenance workload and compliance risk

---

## 📅 Asset Portfolio KPIs

### **Age Distribution (Doughnut Chart)**
Understanding the age profile of assets helps plan for replacement cycles and maintenance strategies.

#### **Assets ≤3 Years Old**
- **What it measures**: Count/percentage of assets purchased or installed within last 3 years
- **Typical Range**: 25-40% of total assets
- **Meaning**: "New" assets still under warranty
- **Color**: Blue
- **Why it matters**: Lower maintenance costs, higher reliability, but higher capital costs

#### **Assets 3-7 Years Old**
- **What it measures**: Assets in their mid-life cycle
- **Typical Range**: 35-45% of total assets
- **Meaning**: "Mature" assets past warranty but still reliable
- **Color**: Purple
- **Why it matters**: Prime operational period with predictable maintenance needs

#### **Assets >7 Years Old**
- **What it measures**: Aging assets approaching end-of-life
- **Typical Range**: 20-35% of total assets
- **Meaning**: "Legacy" assets requiring increased maintenance
- **Color**: Orange/Red
- **Why it matters**: Higher failure rates, replacement planning needed, potential obsolescence

---

## ✅ Availability & Visibility (Doughnut Chart)

**Visualization Type**: Doughnut Chart (Changed from KPI Cards)  
**Location**: Hospital comprehensive KPIs section  
**Purpose**: Visual breakdown of asset status categories

These metrics track how well you can locate and use your assets when needed.

### **Available Now**
- **What it measures**: Assets that are operational and ready for use
- **Calculation**: Total Assets - In Repair - PM Due - Not Seen >30 days
- **Typical Range**: 80-90% of total assets
- **Color**: Green
- **Why it matters**: Directly impacts patient care capacity and operational efficiency

### **Not Seen Recently (7 Days)**
- **What it measures**: Assets that haven't been scanned/tracked in the last week
- **Typical Range**: 2-5% of total assets
- **Color**: Orange
- **What it indicates**: Possible tracking system issues, assets in storage, or lost equipment
- **Action Required**: Low priority - may be in low-use areas

### **Not Seen Recently (30 Days)**
- **What it measures**: Assets missing for over a month
- **Typical Range**: 5-10% of total assets
- **Color**: Red
- **What it indicates**: Lost equipment, tracking failures, or unreported disposals
- **Action Required**: High priority - investigate and locate

### **Under-Utilized Assets**
- **What it measures**: Assets not used in last 30 days but not in repair/PM
- **Typical Range**: 5-12% of total assets
- **Color**: Gray
- **What it indicates**: Overstocking, improper allocation, or seasonal equipment
- **Why it matters**: Opportunity to redistribute resources or reduce inventory costs

---

## 🔧 Preventive Maintenance (PM) Metrics

**Section Update**: Enhanced with visual gauges, charts, and color-coded indicators

PM metrics measure how well maintenance is planned and executed to prevent equipment failures.

### **1. PM Compliance Rate (YTD) - Color-Coded Progress Bar**

**Visualization**: Horizontal progress bar with gradient fill  
**Time Period**: Year-to-Date (January 1 to present date) - Clearly labeled on dashboard  
**Subtitle**: "Year-to-Date (Jan 1 - Present) • PMs completed on or before due date"

- **What it measures**: Percentage of preventive maintenance tasks completed on or before their due date
- **Calculation**: (PMs Completed On-Time / Total PMs Due) × 100
- **Display**: Large percentage on right, progress bar with embedded text
- **Target Ranges**:
  - >92%: Excellent (Green bar)
  - 88-92%: Good (Green bar)
  - 85-88%: Acceptable (Blue/Yellow bar)
  - <85%: Needs improvement (Orange/Red bar)
- **Why it matters**: 
  - Higher compliance = fewer unexpected failures
  - Regulatory compliance (Joint Commission standards)
  - Warranty protection (many warranties void without proper PM)
  - Patient safety (well-maintained equipment is safer)

### **2. PM Due Timeline (Bar Chart)**

**Visualization**: Horizontal bar chart with 3 bars  
**Colors**: Blue (30d) → Purple (60d) → Pink (90d)  
**Location**: Left side of PM section

- **What it measures**: Number of assets requiring PM in the next 30, 60, or 90 days
- **Purpose**: Forward-looking workload planning
- **Typical Values**: 
  - 30 days: 4-8% of total assets
  - 60 days: 6-10% of total assets
  - 90 days: 8-12% of total assets
- **Why it matters**: 
  - Helps schedule technicians and resources
  - Prevents maintenance bottlenecks
  - Allows vendor coordination for specialized equipment

### **3. PM Status Breakdown (Doughnut Chart)**

**Visualization**: Doughnut chart with 4 segments  
**Location**: Right side of PM section  
**Legend**: Shows counts and percentages

**Segments**:

#### **Completed On-Time** (Green)
- PMs finished before due date
- Indicates good compliance
- Target: >85% of all PMs

#### **Pending/In-Progress** (Blue)
- Currently scheduled or being performed
- Normal operational state
- Should be <10% at any given time

#### **Overdue** (Orange)
- Past due date but not critical
- Requires attention
- Should be <3% of total

#### **Critical Overdue** (Red)
- Past due on life-support or critical care equipment
- Immediate action required
- Should be <1% of total

### **4. PM Summary Cards (Below Charts)**

Three compact summary cards with colored left borders:

#### **PM Overdue** (Red border)
- **What it measures**: Number of assets with PM tasks past their due date
- **Typical Range**: 2-5% of total assets
- **Sub-metric**: Critical overdue count
- **Risk Level**: High - overdue PM increases failure risk
- **Why it matters**: 
  - Compliance risk (regulatory violations)
  - Warranty voiding
  - Increased likelihood of equipment failure
  - Patient safety concerns

#### **Completion Rate (Last 30 Days)** (Green border)
- **What it measures**: Percentage of scheduled PMs actually completed in the last month
- **Time Period**: Rolling 30-day window
- **Calculation**: (PMs Completed / PMs Scheduled) × 100
- **Target**: >95% (excellent), 90-95% (good), <90% (action needed)
- **Why it matters**: 
  - Measures maintenance team effectiveness
  - Indicates resource adequacy
  - Short-term performance indicator

#### **Average Delay** (Orange border)
- **What it measures**: Average delay in days for PMs completed after their due date
- **Typical Range**: 3-12 days
- **Sub-metric**: Number of assets affected
- **Calculation**: Average of (Actual Completion Date - Due Date) for late PMs
- **Why it matters**: 
  - Indicates severity of maintenance backlog
  - Helps identify process bottlenecks
  - <7 days = manageable, >14 days = serious issue

---

## 🔨 Repair & Reliability Metrics

**Section Update**: Completely redesigned with gauges, charts, and focus cards

Repair metrics track equipment reliability and maintenance effectiveness.

### **1. Equipment In-Repair Rate - Color-Coded Gauge Bar**

**Visualization**: Horizontal bar with dynamic color based on value  
**Subtitle**: "Current snapshot • Lower is better"  
**Benchmarks**: Displayed below bar (0%, 4%, 8%, 12%+)

- **What it measures**: Percentage of assets currently under repair
- **Calculation**: (Assets In Repair / Total Assets) × 100
- **Time Period**: Current snapshot (real-time)
- **Color Coding**:
  - 🟢 **0-4%**: Excellent (Green gradient)
  - 🔵 **4-6%**: Good (Blue gradient)
  - 🟠 **6-8%**: Acceptable (Orange gradient)
  - 🔴 **8%+**: Critical (Red gradient)
- **What It Indicates**:
  - 2-5%: Excellent (normal wear and tear)
  - 5-8%: Acceptable (may indicate aging fleet)
  - >8%: Concerning (equipment reliability issues)
- **Why it matters**: 
  - High rates reduce available equipment pool
  - Indicates overall fleet health
  - Impacts operational capacity

### **2. Repair Status Overview (Doughnut Chart)**

**Visualization**: Doughnut chart with 3 segments  
**Location**: Left side of repair section  
**Legend**: Shows counts and percentages

**Segments**:

#### **Operational** (Green)
- Assets working properly
- Not in repair or maintenance
- Target: >90% of fleet

#### **First-Time Repairs** (Orange)
- Being repaired for the first time in 90 days
- Normal maintenance activity
- Acceptable: 5-10%

#### **Repeat Repairs** (Red)
- Repaired 2+ times within 90 days
- Problem assets requiring attention
- Warning: >2% indicates reliability issues

### **3. Repeat Repairs Focus Card**

**Visualization**: Large feature card with gradient background  
**Location**: Right side of repair section  
**Design**: Red gradient background for urgency

**Main Metrics**:

- **Large Count Display**: Number of assets with repeat repairs (3.5rem font)
- **Percentage Display**: Percentage of total assets affected (2rem font)

**Smart Indicators**:

#### **Reliability Status**
- **✓ Good**: <1% repeat repairs
- **⚠ Fair**: 1-2% repeat repairs  
- **❌ Poor**: >2% repeat repairs

#### **Action Needed**
- **Monitor**: <1% (routine observation)
- **Review**: 1-2% (investigate causes)
- **Urgent**: >2% (immediate action required)

**Why Repeat Repairs Matter**:
- Equipment reliability issues
- Incomplete repairs or misdiagnosis
- Assets approaching end-of-life
- Training issues for repair staff
- Higher total cost of ownership
- Reduced reliability for patient care
- Replacement candidates
- Quality control for repair processes

---

## 📄 Lease Management Metrics

Track lease contracts and expiration to prevent service interruptions and optimize renewals.

### **Lease Expiry Tracker (Interactive Cards)**

**Location**: Hospital dashboard  
**Layout**: Three clickable cards in a row  
**Interaction**: Click to open modal with detailed asset list

#### **0-30 Days Card** (Critical - Red)
- **Status**: Critical
- **Action**: Immediate action required
- **Why it matters**: 
  - Risk of service interruption
  - Auto-renewal at unfavorable rates
  - Emergency replacement needed

#### **31-60 Days Card** (Urgent - Orange)
- **Status**: Urgent
- **Action**: Negotiate renewals now
- **Why it matters**: 
  - Last chance for competitive bidding
  - Time to evaluate alternatives
  - Negotiate better terms

#### **61-90 Days Card** (Plan - Yellow)
- **Status**: Plan
- **Action**: Begin renewal discussions
- **Why it matters**: 
  - Strategic planning window
  - Budget preparation time
  - Vendor comparison opportunity

### **Lease Assets Modal (Click Details)**

When clicking on any expiry card, a modal displays:
- **Asset ID**: Unique identifier for tracking
- **Product/Model**: What equipment is expiring
- **Department**: Who is using it (stakeholder for renewal decision)
- **Zone**: Where it's located (logistics for return/replacement)
- **Expiry Date**: Exact contract end date
- **Days to Expiry**: Countdown for urgency
- **Urgency Indicator**: Visual color-coding (red/orange/yellow)
- **Sorting**: Sortable by expiry date or urgency

**Why Lease Tracking Matters**:

Unmanaged lease expirations can result in:
- **Auto-Renewals**: At unfavorable terms (often 15-30% price increases)
- **Service Interruptions**: Equipment removed mid-contract dispute
- **Emergency Purchases**: Buying at retail prices instead of negotiated rates
- **Budget Surprises**: Unexpected large renewals hitting wrong fiscal periods

---

## 📈 Chart Visualizations Explained

### **Asset Categories Distribution (Pie Chart)**
- **Location**: Assets Dashboard
- **What it shows**: Breakdown of assets by category/type
- **Purpose**: Understand equipment mix across the organization
- **Why it matters**: 
  - Identifies major equipment categories for specialized maintenance planning
  - Budget allocation by category
  - Vendor management priorities

### **Zone Distribution (Bar Chart)**
- **Location**: Hospital-specific Dashboard (Zone & Repair Status section)
- **What it shows**: Number of assets in each physical zone within a hospital
- **Purpose**: Geographic asset distribution
- **Why it matters**: 
  - Maintenance routing optimization
  - Asset retrieval planning
  - Identifies overstocked or understocked areas

### **Repair Status (Doughnut Chart)**
- **Location**: Hospital-specific Dashboard (Zone & Repair Status section)
- **What it shows**: Utilized vs. Not Utilized assets
- **Calculation**: 
  - Not Utilized = Assets "In Repair"
  - Utilized = All other assets
- **Purpose**: Real-time utilization snapshot
- **Why it matters**: Operational capacity indicator

### **PM Due Timeline (Bar Chart)**
- **Location**: Hospital PM section
- **Layout**: Horizontal bars
- **What it shows**: Assets due for PM in 30/60/90 day windows
- **Colors**: Blue → Purple → Pink (progressive urgency)
- **Purpose**: Forward-looking maintenance planning
- **Why it matters**: Resource scheduling and workload forecasting

### **PM Status Breakdown (Doughnut Chart)**
- **Location**: Hospital PM section
- **Segments**:
  - Completed On-Time: PMs finished before due date
  - Pending/In-Progress: Currently scheduled or being performed
  - Overdue: Past due date
  - Critical Overdue: Past due on critical equipment
- **Purpose**: Current PM compliance status
- **Why it matters**: Identifies immediate compliance risks

### **Age Distribution (Doughnut Chart)**
- **Location**: Hospital comprehensive KPIs
- **What it shows**: Asset age breakdown (≤3y, 3-7y, >7y)
- **Colors**: Blue (new), Purple (mature), Orange/Red (aging)
- **Purpose**: Fleet age profile
- **Why it matters**: Replacement planning and budget forecasting

### **Availability & Visibility (Doughnut Chart)**
- **Location**: Hospital comprehensive KPIs
- **What it shows**: Asset status categories
- **Segments**:
  - Available Now (Green): Ready for use
  - Not Seen 7d (Orange): Missing short-term
  - Not Seen 30d (Red): Missing long-term
  - Under-Utilized (Gray): Not recently used
- **Purpose**: Asset visibility and availability health
- **Why it matters**: Operational readiness and tracking system effectiveness

### **Repair Breakdown (Doughnut Chart)**
- **Location**: Hospital repair section
- **What it shows**: Asset operational status
- **Segments**:
  - Operational (Green): Working assets
  - First-Time Repairs (Orange): Current repairs
  - Repeat Repairs (Red): Problem assets
- **Purpose**: Equipment reliability analysis
- **Why it matters**: Identifies assets needing replacement or investigation

### **Scan Freshness (Bar Chart)**
- **Location**: Hospital comprehensive KPIs (if implemented)
- **What it shows**: Assets scanned in last 24h/72h/30d
- **Purpose**: Tracking system activity monitoring
- **Why it matters**: Ensures RFID/tracking system effectiveness

---

## 🎯 How to Use These KPIs

### **Daily Operations**
- **Monitor**: In-Repair Rate, Available Now, PM Overdue, Critical Overdue
- **Goal**: Ensure operational capacity and patient safety
- **Action**: Address red/critical indicators immediately

### **Weekly Reviews**
- **Monitor**: PM Compliance Rate, Completion Rate (30d), Lease Expiry 0-30 days
- **Goal**: Maintain compliance and prevent service interruptions
- **Action**: Review overdue items and upcoming deadlines

### **Monthly Planning**
- **Monitor**: PM Due (30/60/90 days), Repeat Repairs, Lease Expiry Timeline
- **Goal**: Resource scheduling and preventive action
- **Action**: Plan maintenance schedules and lease renewals

### **Quarterly Strategy**
- **Monitor**: Age Distribution, Under-Utilized Assets, Repair Trends
- **Goal**: Capital planning and asset optimization
- **Action**: Identify replacement needs and redistribution opportunities

### **Annual Review**
- **Monitor**: Total Asset Value, Owned vs. Leased mix, Fleet Age Profile
- **Goal**: Strategic investment decisions and budget planning
- **Action**: Long-term capital planning and contract negotiations

---

## 📋 KPI Benchmarks & Targets

| KPI | Excellent | Good | Acceptable | Poor | Color Code |
|-----|-----------|------|------------|------|------------|
| PM Compliance (YTD) | >92% | 88-92% | 85-88% | <85% | Green/Yellow/Red |
| PM Completion Rate (30d) | >95% | 90-95% | 85-90% | <85% | Green/Orange/Red |
| In-Repair Rate | <4% | 4-6% | 6-8% | >8% | Green/Blue/Orange/Red |
| Available Now | >88% | 85-88% | 80-85% | <80% | N/A |
| Not Seen (30 days) | <5% | 5-8% | 8-12% | >12% | N/A |
| PM Overdue | <2% | 2-4% | 4-6% | >6% | N/A |
| Repeat Repairs (90d) | <1% | 1-2% | 2-3% | >3% | Good/Fair/Poor |
| Avg Days Late (PM) | <5 days | 5-8 days | 8-12 days | >12 days | N/A |
| Lease Expiring (0-30d) | <10 | 10-20 | 20-40 | >40 | Critical/Urgent |

---

## 💡 Key Insights

### **Why PM Compliance Matters Most**
Preventive Maintenance Compliance is arguably the single most important KPI because it:
1. **Prevents Failures**: Well-maintained equipment fails less often
2. **Regulatory Compliance**: Required by Joint Commission, CMS, and state regulations
3. **Warranty Protection**: Manufacturers void warranties without proper PM documentation
4. **Patient Safety**: Equipment failures can directly impact patient outcomes
5. **Cost Control**: Preventive maintenance is 3-5x cheaper than reactive repairs

### **Why Visual Indicators Matter**
The dashboard now uses:
- **Color-coded bars**: Instant understanding of performance vs. benchmarks
- **Progress gauges**: Visual representation of compliance and rates
- **Doughnut charts**: Easy-to-grasp proportional breakdowns
- **Time period badges**: Clear context for all metrics
- **Smart status indicators**: Automated guidance (Monitor/Review/Urgent)

### **Why Tracking "Not Seen" Assets Matters**
Assets not seen for 30+ days represent:
- **Lost Equipment**: Average hospital loses 10-15% of movable equipment annually
- **Financial Loss**: $1-4 million per year for a 500-bed hospital
- **Operational Inefficiency**: Staff time wasted searching for equipment
- **Capital Waste**: Purchasing duplicates of equipment you already own

### **Why Lease Tracking Matters**
The clickable lease expiry tracker prevents:
- **Auto-Renewals**: At unfavorable terms (often 15-30% price increases)
- **Service Interruptions**: Equipment removed mid-contract dispute
- **Emergency Purchases**: Buying at retail prices instead of negotiated rates
- **Budget Surprises**: Unexpected large renewals hitting wrong fiscal periods

### **Why the In-Repair Rate Gauge Matters**
Color-coded visualization instantly shows:
- **Green (0-4%)**: Healthy fleet, normal operations
- **Blue (4-6%)**: Acceptable, monitor trends
- **Orange (6-8%)**: Action needed, investigate causes
- **Red (8%+)**: Critical, immediate intervention required

---

## 🆕 What's New in Dashboard v2.0

### **Enhanced Visualizations**
1. **PM Compliance**: From simple number to color-coded progress bar with YTD context
2. **Repair Rate**: From card to dynamic gauge with color-coded thresholds
3. **Availability**: From cards to doughnut chart for better visual comprehension
4. **PM Metrics**: From 8 separate cards to integrated charts and summary cards
5. **Repair Metrics**: From 4 basic cards to comprehensive visual breakdown

### **Added Context**
- **Time Period Badges**: "Currently Due or Overdue" on PM Due card
- **Time Period Labels**: "Year-to-Date", "Current snapshot", "Last 30 Days"
- **Benchmark Guides**: Visual scales showing Excellent/Good/Acceptable/Critical ranges

### **Improved Decision Support**
- **Smart Indicators**: Reliability Status (Good/Fair/Poor) with automatic Action Needed (Monitor/Review/Urgent)
- **Color Coding**: Automatic color changes based on performance thresholds
- **Visual Hierarchy**: Most critical information displayed prominently

### **Removed Redundancy**
- Eliminated duplicate "Utilization Summary" that repeated repair status information
- Removed standalone "Lease Expiring Timeline" chart (data still available in Lease Expiry Tracker cards)

---

## 📞 Support & Questions

This KPI framework is designed to provide comprehensive visibility into your healthcare asset management operations. Each metric tells a part of the story - together they enable data-driven decisions that improve patient care, reduce costs, and ensure regulatory compliance.

The v2.0 visual enhancements make complex data instantly understandable through:
- Color-coded indicators
- Progress bars and gauges
- Doughnut and bar charts
- Smart status indicators
- Time-period context

**Document Version**: 2.0  
**Last Updated**: October 2025  
**Dashboard Application**: Healthcare Asset Management System  
**Major Update**: Visual Analytics Enhancement
