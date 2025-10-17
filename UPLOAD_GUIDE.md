# Excel Upload Feature Guide

## 📊 Overview

Your dashboard now has automatic Excel file upload functionality. When you upload a hospital health case system Excel file, the dashboard will:

1. ✅ Automatically process the data
2. 📈 Create multiple charts based on the data columns
3. 🔢 Update dashboard metrics with your actual data
4. 💾 Save the processed data for future sessions

## 🚀 How to Use

### Step 1: Prepare Your Excel File
- Ensure your Excel file is in `.xlsx` or `.xls` format
- File should contain hospital/health case data with clear column headers
- Recommended columns (but works with any structure):
  - Numeric columns (e.g., patient count, revenue, cases, etc.)
  - Categorical columns (e.g., department, status, hospital name, etc.)
  - Date columns (e.g., admission date, discharge date, etc.)

### Step 2: Upload the File
1. Look for the **"📤 Upload Excel"** button in the sidebar (left side)
2. Click the button
3. Select your Excel file
4. Wait for the upload confirmation message
5. The page will automatically reload with your data

### Step 3: View Your Data
After upload, you'll see:
- **Executive Dashboard**: Key metrics and business-level charts
- **Operational Dashboard**: Detailed operational metrics and charts
- All charts are automatically generated based on your data structure

## 📊 Automatic Chart Generation

The system intelligently creates charts based on your data:

1. **Bar Charts**: For numeric data summaries
2. **Pie Charts**: For categorical distributions
3. **Line Charts**: For time-series data (if date columns exist)
4. **Top Records Charts**: Shows top items by category

### Chart Features:
- **Interactive**: Hover over chart elements to see details
- **Deletable**: Click the ❌ button to remove unwanted charts
- **Responsive**: Charts adapt to screen size

## 🎨 Managing Charts

### Delete a Chart
- Click the **×** button in the top-right corner of any chart
- Confirm deletion
- The chart will be removed (until you reload the page)

### Add Charts Back
- Upload the file again to regenerate all charts
- The system will create the same charts based on the data

## 📈 Dashboard Metrics

### Executive Dashboard Metrics
The system automatically extracts:
- First 3 numeric columns as key metrics
- Total record count
- Metric names from column headers

### Operational Dashboard Metrics
Shows:
- Total records in the uploaded file
- Number of categorical fields
- Data completeness percentage
- Average values from numeric columns

## 💡 Tips

1. **Column Names Matter**: Use clear, descriptive column names - they become chart titles
2. **Data Quality**: Clean data produces better charts
3. **File Size**: Maximum upload size is 16MB
4. **Reload Anytime**: Upload a new file to update all data and charts
5. **Persistent Data**: Your last uploaded data is saved and loads automatically

## 🔧 Technical Details

- **Supported Formats**: `.xlsx`, `.xls`
- **Processing Library**: Pandas (handles complex data structures)
- **Chart Library**: Chart.js (beautiful, interactive charts)
- **Data Storage**: JSON file (uploads folder is temporary, processed data is saved)

## 📝 Example Use Cases

### Hospital Management
Upload patient data with columns like:
- Patient Count, Revenue, Department, Admission Date
- Charts: Patient distribution by department, revenue over time

### Health Case System
Upload case data with columns like:
- Case Count, Status, Priority, Date Opened, Assigned To
- Charts: Cases by status, priority distribution, case trends

### Resource Tracking
Upload resource data with columns like:
- Resource Type, Quantity, Cost, Location, Department
- Charts: Resources by type, cost analysis, department distribution

## 🆘 Troubleshooting

**Upload fails?**
- Check file format (.xlsx or .xls only)
- Ensure file is not corrupted
- Try reducing file size if too large

**No charts appearing?**
- Make sure Excel has data rows (not just headers)
- Check that columns contain actual values
- Look at browser console for error messages

**Charts look wrong?**
- Verify column data types are correct
- Check for consistent data formats
- Re-upload with cleaned data

## 🔄 Next Steps

After uploading your data, you can:
1. Navigate between Executive and Operational dashboards
2. Delete charts you don't need
3. Upload new data anytime to refresh the dashboard
4. Future: Add custom charts or modify existing ones

---

**Need to customize?** The chart generation logic is in `data_processor.py` - you can modify it to create specific charts for your use case.

