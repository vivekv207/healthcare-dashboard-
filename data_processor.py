import pandas as pd
import numpy as np
import json
from datetime import datetime
import os

class DataProcessor:
    def __init__(self):
        self.data = None
        self.data_file = 'uploaded_data.json'
        self.load_saved_data()
    
    def load_saved_data(self):
        """Load previously uploaded data if exists"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.data = json.load(f)
            except:
                self.data = None
    
    def save_data(self):
        """Save processed data to file"""
        if self.data:
            with open(self.data_file, 'w') as f:
                json.dump(self.data, f)
    
    def process_excel(self, file_path):
        """Process Excel file and extract data for dashboards"""
        try:
            # Read Excel file
            df = pd.read_excel(file_path)
            
            # Basic data cleaning
            df = df.replace([np.inf, -np.inf], np.nan)
            
            # Store original data (without auto-generating charts)
            self.data = {
                'upload_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'columns': list(df.columns),
                'row_count': len(df),
                'raw_data': df.to_dict('records'),
                'summary': self.generate_summary(df),
                'charts': []  # Empty charts array - will be populated manually
            }
            
            self.save_data()
            print(f"[OK] Data processed: {len(df)} rows, {len(df.columns)} columns")
            print(f"[OK] Columns detected: {', '.join(df.columns[:5])}...")
            return True, f"Data uploaded successfully! {len(df)} rows, {len(df.columns)} columns"
        
        except Exception as e:
            print(f"[ERROR] Error processing file: {str(e)}")
            return False, f"Error processing file: {str(e)}"
    
    def generate_summary(self, df):
        """Generate summary statistics"""
        summary = {}
        
        # Numeric columns analysis
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            summary[col] = {
                'mean': float(df[col].mean()) if not df[col].isna().all() else 0,
                'sum': float(df[col].sum()) if not df[col].isna().all() else 0,
                'min': float(df[col].min()) if not df[col].isna().all() else 0,
                'max': float(df[col].max()) if not df[col].isna().all() else 0,
                'count': int(df[col].count())
            }
        
        # Categorical columns analysis
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            value_counts = df[col].value_counts().head(10).to_dict()
            summary[col] = {
                'unique_count': int(df[col].nunique()),
                'top_values': {str(k): int(v) for k, v in value_counts.items()}
            }
        
        return summary
    
    def get_data_info(self):
        """Get basic information about uploaded data"""
        if not self.data:
            return None
        
        return {
            'upload_date': self.data.get('upload_date'),
            'row_count': self.data.get('row_count'),
            'column_count': len(self.data.get('columns', [])),
            'columns': self.data.get('columns', [])
        }
    
    def get_operational_metrics(self):
        """Get operational dashboard metrics"""
        if not self.data:
            return {
                'total_records': 0,
                'total_categories': 0,
                'data_completeness': 0,
                'avg_value': 0
            }
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Calculate metrics
        total_records = len(df)
        total_categories = sum(df.select_dtypes(include=['object']).nunique())
        
        # Data completeness (percentage of non-null values)
        total_cells = df.size
        non_null_cells = df.count().sum()
        data_completeness = (non_null_cells / total_cells * 100) if total_cells > 0 else 0
        
        # Average of numeric columns
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        avg_value = df[numeric_cols].mean().mean() if len(numeric_cols) > 0 else 0
        
        return {
            'total_records': int(total_records),
            'total_categories': int(total_categories),
            'data_completeness': round(data_completeness, 2),
            'avg_value': round(float(avg_value), 2) if not np.isnan(avg_value) else 0
        }
    
    def get_charts(self):
        """Get stored charts"""
        if not self.data:
            return []
        return self.data.get('charts', [])
    
    def get_executive_metrics(self):
        """Get all executive level metrics from uploaded data"""
        if not self.data or not self.data.get('raw_data'):
            print("No data available")
            return {
                'hospital_count': 0,
                'total_assets': 0,
                'department_count': 0,
                'owned_asset_value': 0,
                'column_found': None
            }
        
        df = pd.DataFrame(self.data['raw_data'])
        
        total_assets = len(df)
        
        # Find hospital/facility column
        hospital_keywords = ['hospital', 'facility', 'institution', 'clinic', 'center']
        hospital_column = None
        for col in df.columns:
            col_lower = col.lower()
            for keyword in hospital_keywords:
                if keyword in col_lower:
                    hospital_column = col
                    break
            if hospital_column:
                break
        
        if hospital_column:
            hospital_count = df[hospital_column].nunique()
            print(f"Found hospital column: {hospital_column}, Count: {hospital_count}")
        else:
            hospital_count = 0
            print(f"No hospital column found. Columns available: {list(df.columns)}")
        
        # Find department column
        department_column = None
        for col in df.columns:
            if 'department' in col.lower():
                department_column = col
                break
        
        if department_column:
            department_count = df[department_column].nunique()
            print(f"Found department column: {department_column}, Count: {department_count}")
        else:
            department_count = 0
            print(f"No department column found.")
        
        # Find ownership column and count owned/leased assets
        ownership_column = None
        for col in df.columns:
            if 'rented' in col.lower() or 'leased' in col.lower() or 'ownership' in col.lower():
                ownership_column = col
                break
        
        if ownership_column:
            owned_assets_count = len(df[df[ownership_column] == 'Owned'])
            leased_assets_count = len(df[df[ownership_column] != 'Owned'])
            print(f"Found ownership column: {ownership_column}, Owned: {owned_assets_count}, Leased: {leased_assets_count}")
        else:
            owned_assets_count = 0
            leased_assets_count = 0
            print(f"No ownership column found.")
        
        return {
            'hospital_count': int(hospital_count),
            'total_assets': int(total_assets),
            'department_count': int(department_count),
            'owned_assets_count': int(owned_assets_count),
            'leased_assets_count': int(leased_assets_count),
            'owned_asset_value': 0,  # Placeholder for owned asset value
            'column_found': hospital_column,
            'columns_available': list(df.columns)
        }
    
    def get_hospitals_list(self):
        """Get list of all hospitals with their asset counts"""
        if not self.data or not self.data.get('raw_data'):
            return []
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility/hospital column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return []
        
        # Group by facility and count assets
        hospital_counts = df.groupby(facility_column).size().reset_index(name='asset_count')
        hospital_counts = hospital_counts.sort_values('asset_count', ascending=False)
        
        return hospital_counts.to_dict('records')
    
    def get_assets_list(self):
        """Get list of all assets"""
        if not self.data or not self.data.get('raw_data'):
            return []
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Return assets with key columns if available
        columns_to_show = ['PRODUCT', 'SERIAL NO.', 'FACILITY', 'DEPARTMENT', 'Price']
        available_columns = [col for col in columns_to_show if col in df.columns]
        
        if available_columns:
            assets = df[available_columns].head(100).to_dict('records')
            return assets
        
        return df.head(100).to_dict('records')
    
    def get_departments_list(self):
        """Get list of all departments with their asset counts"""
        if not self.data or not self.data.get('raw_data'):
            return []
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find department column
        department_column = None
        for col in df.columns:
            if 'department' in col.lower():
                department_column = col
                break
        
        if not department_column:
            return []
        
        # Group by department and count assets
        dept_counts = df.groupby(department_column).size().reset_index(name='asset_count')
        dept_counts = dept_counts.sort_values('asset_count', ascending=False)
        
        return dept_counts.to_dict('records')
    
    def get_owned_assets_list(self):
        """Get list of owned assets (where Rented/Leased = 'Owned')"""
        if not self.data or not self.data.get('raw_data'):
            return []
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Filter for owned assets
        if 'Rented/Leased' in df.columns:
            owned_df = df[df['Rented/Leased'] == 'Owned']
        else:
            owned_df = df  # If no column, return all
        
        # Return owned assets with key columns
        columns_to_show = ['PRODUCT', 'SERIAL NO.', 'FACILITY', 'DEPARTMENT', 'Price', 'Rented/Leased']
        available_columns = [col for col in columns_to_show if col in owned_df.columns]
        
        if available_columns:
            assets = owned_df[available_columns].head(100).to_dict('records')
            return assets
        
        return owned_df.head(100).to_dict('records')
    
    def get_leased_assets_list(self):
        """Get list of leased assets"""
        if not self.data or not self.data.get('raw_data'):
            return []
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Filter for leased assets
        if 'Rented/Leased' in df.columns:
            leased_df = df[df['Rented/Leased'] != 'Owned']
        else:
            # Try to find ownership column with different names
            ownership_col = None
            for col in df.columns:
                if 'rented' in col.lower() or 'leased' in col.lower() or 'ownership' in col.lower():
                    ownership_col = col
                    break
            
            if ownership_col:
                leased_df = df[df[ownership_col] != 'Owned']
            else:
                leased_df = df  # If no column, return all
        
        # Return leased assets with key columns
        columns_to_show = ['PRODUCT', 'SERIAL NO.', 'FACILITY', 'DEPARTMENT', 'Price', 'Rented/Leased']
        available_columns = [col for col in columns_to_show if col in leased_df.columns]
        
        if available_columns:
            assets = leased_df[available_columns].head(100).to_dict('records')
            return assets
        
        return leased_df.head(100).to_dict('records')
    
    def get_asset_categories_data(self):
        """Get asset categories distribution for pie chart"""
        if not self.data or not self.data.get('raw_data'):
            return {'labels': [], 'values': []}
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Look for category column - check common column names
        category_keywords = ['category', 'type', 'product', 'equipment', 'class']
        category_column = None
        
        for col in df.columns:
            col_lower = col.lower()
            for keyword in category_keywords:
                if keyword in col_lower:
                    category_column = col
                    break
            if category_column:
                break
        
        if not category_column:
            print(f"No category column found. Available columns: {list(df.columns)}")
            return {'labels': [], 'values': [], 'column_found': None}
        
        print(f"Found category column: {category_column}")
        
        # Get value counts for the category column
        category_counts = df[category_column].value_counts().head(10)  # Top 10 categories
        
        return {
            'labels': category_counts.index.tolist(),
            'values': category_counts.values.tolist(),
            'column_found': category_column,
            'total_categories': len(df[category_column].unique())
        }
    
    def get_hospitals_dropdown(self):
        """Get list of hospitals for dropdown"""
        if not self.data or not self.data.get('raw_data'):
            return []
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility/hospital column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return []
        
        # Get unique hospitals, convert to strings, and sort alphabetically
        hospitals = sorted([str(x) for x in df[facility_column].unique() if pd.notna(x)])
        return hospitals
    
    def get_hospital_kpis(self, hospital_name):
        """Get KPIs for a specific hospital"""
        if not self.data or not self.data.get('raw_data'):
            return None
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return None
        
        # Filter data for this hospital (convert to string for comparison)
        hospital_df = df[df[facility_column].astype(str) == str(hospital_name)]
        
        if hospital_df.empty:
            return None
        
        # Calculate KPIs
        total_assets = len(hospital_df)
        
        # Find ownership column
        ownership_column = None
        for col in hospital_df.columns:
            if 'rented' in col.lower() or 'leased' in col.lower() or 'ownership' in col.lower():
                ownership_column = col
                break
        
        # Calculate owned/leased percentages
        if ownership_column:
            owned_count = len(hospital_df[hospital_df[ownership_column] == 'Owned'])
            leased_count = len(hospital_df[hospital_df[ownership_column] != 'Owned'])
            owned_percentage = (owned_count / total_assets * 100) if total_assets > 0 else 0
            leased_percentage = (leased_count / total_assets * 100) if total_assets > 0 else 0
        else:
            owned_count = 0
            leased_count = 0
            owned_percentage = 0
            leased_percentage = 0
        
        # Find price column
        price_column = None
        for col in hospital_df.columns:
            if 'price' in col.lower() or 'value' in col.lower() or 'cost' in col.lower():
                price_column = col
                break
        
        # Calculate asset values
        if price_column:
            # Convert to numeric, handling any non-numeric values
            hospital_df[price_column] = pd.to_numeric(hospital_df[price_column], errors='coerce')
            average_asset_value = hospital_df[price_column].mean()
            total_asset_value = hospital_df[price_column].sum()
            
            # Handle NaN values
            if pd.isna(average_asset_value):
                average_asset_value = 0
            if pd.isna(total_asset_value):
                total_asset_value = 0
        else:
            average_asset_value = 0
            total_asset_value = 0
        
        # Find department column
        department_column = None
        for col in hospital_df.columns:
            if 'department' in col.lower():
                department_column = col
                break
        
        departments_covered = hospital_df[department_column].nunique() if department_column else 0
        
        # Find zone column
        zone_column = None
        for col in hospital_df.columns:
            if 'zone' in col.lower():
                zone_column = col
                break
        
        zones_count = hospital_df[zone_column].nunique() if zone_column else 0
        
        # Calculate PM due count (dummy data: 15-30% of total assets)
        import random
        random.seed(hash(hospital_name) % (2**32))  # Consistent per hospital
        pm_percentage = random.uniform(0.15, 0.30)
        pm_due_count = int(total_assets * pm_percentage)
        
        # Calculate total beds (dummy data based on hospital size)
        # Typical ratio: 3-8 assets per bed for hospitals
        # Larger hospitals tend to have more assets per bed
        assets_per_bed_ratio = random.uniform(4.5, 7.5)
        total_beds = int(total_assets / assets_per_bed_ratio)
        # Ensure reasonable range (50-1000 beds)
        total_beds = max(50, min(1000, total_beds))
        
        return {
            'hospital_name': hospital_name,
            'total_assets': int(total_assets),
            'total_beds': int(total_beds),
            'owned_assets_percentage': round(owned_percentage, 2),
            'leased_assets_percentage': round(leased_percentage, 2),
            'average_asset_value': round(float(average_asset_value), 2),
            'total_asset_value': round(float(total_asset_value), 2),
            'departments_covered': int(departments_covered),
            'zones_count': int(zones_count),
            'pm_due_count': int(pm_due_count)
        }
    
    def get_pm_due_by_hospital(self, page=1, per_page=10):
        """Get PM due count by hospital (dummy data based on actual asset counts)"""
        if not self.data or not self.data.get('raw_data'):
            return {'hospitals': [], 'pm_counts': [], 'total_pages': 0, 'current_page': 1}
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return {'hospitals': [], 'pm_counts': [], 'total_pages': 0, 'current_page': 1}
        
        # Get asset counts per hospital (convert to string to handle mixed types)
        hospital_counts = df[facility_column].astype(str).value_counts().sort_index()
        
        # Generate realistic PM due counts (15-30% of total assets per hospital)
        import random
        random.seed(42)  # For consistent dummy data
        
        hospitals = []
        pm_counts = []
        
        for hospital, asset_count in hospital_counts.items():
            # Skip null/empty values and 'nan' strings
            if hospital and str(hospital).strip() and str(hospital).lower() != 'nan':
                # Generate PM due count as 15-30% of total assets
                pm_percentage = random.uniform(0.15, 0.30)
                pm_count = int(asset_count * pm_percentage)
                hospitals.append(str(hospital))
                pm_counts.append(pm_count)
        
        # Calculate pagination
        total_hospitals = len(hospitals)
        total_pages = (total_hospitals + per_page - 1) // per_page
        
        # Ensure page is within bounds
        page = max(1, min(page, total_pages if total_pages > 0 else 1))
        
        # Get the slice for current page
        start_idx = (page - 1) * per_page
        end_idx = start_idx + per_page
        
        return {
            'hospitals': hospitals[start_idx:end_idx],
            'pm_counts': pm_counts[start_idx:end_idx],
            'total_pages': total_pages,
            'current_page': page,
            'total_hospitals': total_hospitals
        }
    
    def get_hospital_repair_status(self, hospital_name):
        """Get repair status distribution for a specific hospital (dummy data)"""
        if not self.data or not self.data.get('raw_data'):
            return {'labels': [], 'values': [], 'utilized': 0, 'not_utilized': 0}
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return {'labels': [], 'values': [], 'utilized': 0, 'not_utilized': 0}
        
        # Filter data for this hospital
        hospital_df = df[df[facility_column].astype(str) == str(hospital_name)]
        
        if hospital_df.empty:
            return {'labels': [], 'values': [], 'utilized': 0, 'not_utilized': 0}
        
        total_assets = len(hospital_df)
        
        # Generate realistic repair status distribution (dummy data)
        import random
        random.seed(hash(hospital_name) % (2**32))  # Consistent per hospital
        
        # Define repair statuses
        statuses = {
            'Operational': int(total_assets * random.uniform(0.50, 0.60)),
            'Under Warranty': int(total_assets * random.uniform(0.15, 0.20)),
            'Maintenance Due': int(total_assets * random.uniform(0.08, 0.12)),
            'In Repair': int(total_assets * random.uniform(0.03, 0.05)),
            'Pending Repair': int(total_assets * random.uniform(0.02, 0.04)),
            'Out of Service': int(total_assets * random.uniform(0.005, 0.01))
        }
        
        # Adjust to match total
        current_total = sum(statuses.values())
        diff = total_assets - current_total
        statuses['Operational'] += diff
        
        # Calculate utilized vs not utilized
        not_utilized_statuses = ['In Repair', 'Pending Repair', 'Maintenance Due']
        not_utilized = sum(statuses[status] for status in not_utilized_statuses if status in statuses)
        utilized = total_assets - not_utilized
        
        return {
            'labels': list(statuses.keys()),
            'values': list(statuses.values()),
            'utilized': utilized,
            'not_utilized': not_utilized,
            'statuses': statuses
        }
    
    def get_hospital_zones_chart_data(self, hospital_name):
        """Get zone-wise asset distribution for a specific hospital"""
        if not self.data or not self.data.get('raw_data'):
            return {'labels': [], 'values': []}
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return {'labels': [], 'values': []}
        
        # Filter data for this hospital
        hospital_df = df[df[facility_column].astype(str) == str(hospital_name)]
        
        if hospital_df.empty:
            return {'labels': [], 'values': []}
        
        # Find zone column
        zone_column = None
        for col in hospital_df.columns:
            if 'zone' in col.lower():
                zone_column = col
                break
        
        if not zone_column:
            return {'labels': [], 'values': [], 'message': 'No zone data available'}
        
        # Get zone counts
        zone_counts = hospital_df[zone_column].value_counts().sort_index()
        
        # Filter out null/empty zones
        zone_counts = zone_counts[zone_counts.index.notna()]
        
        if zone_counts.empty:
            return {'labels': [], 'values': [], 'message': 'No zone data available'}
        
        return {
            'labels': [str(x) for x in zone_counts.index.tolist()],
            'values': zone_counts.values.tolist(),
            'total_zones': len(zone_counts)
        }
    
    def get_comprehensive_hospital_kpis(self, hospital_name):
        """Get comprehensive KPIs for a specific hospital (includes system overview, PM, availability, etc.)"""
        if not self.data or not self.data.get('raw_data'):
            return None
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return None
        
        # Filter data for this hospital
        hospital_df = df[df[facility_column].astype(str) == str(hospital_name)].copy()
        
        if hospital_df.empty:
            return None
        
        import random
        random.seed(hash(hospital_name) % (2**32))
        
        total_assets = len(hospital_df)
        
        # System Overview Metrics
        total_beds = random.randint(150, 500)  # Dummy beds data
        assets_per_bed = round(total_assets / total_beds, 2)
        
        # Critical category per bed (e.g., Infusion Pumps)
        critical_assets_count = int(total_assets * random.uniform(0.08, 0.15))
        critical_per_bed = round(critical_assets_count / total_beds, 3)
        
        # RFID Coverage
        rfid_coverage = round(random.uniform(65, 95), 1)
        
        # Actively Tracked Assets (seen in last 30 days)
        actively_tracked = int(total_assets * random.uniform(0.75, 0.92))
        actively_tracked_pct = round((actively_tracked / total_assets) * 100, 1)
        
        # Scan Freshness
        scan_24h = int(total_assets * random.uniform(0.60, 0.75))
        scan_72h = int(total_assets * random.uniform(0.75, 0.88))
        scan_30d = int(total_assets * random.uniform(0.85, 0.95))
        
        scan_24h_pct = round((scan_24h / total_assets) * 100, 1)
        scan_72h_pct = round((scan_72h / total_assets) * 100, 1)
        scan_30d_pct = round((scan_30d / total_assets) * 100, 1)
        
        # Asset Portfolio - Age Distribution
        age_3y_or_less = int(total_assets * random.uniform(0.25, 0.40))
        age_3_7y = int(total_assets * random.uniform(0.35, 0.45))
        age_over_7y = total_assets - age_3y_or_less - age_3_7y
        
        # Availability & Visibility
        in_repair = int(total_assets * random.uniform(0.03, 0.08))
        pm_due = int(total_assets * random.uniform(0.05, 0.12))
        not_seen_30d = int(total_assets * random.uniform(0.05, 0.10))
        available_now = total_assets - in_repair - pm_due - not_seen_30d
        
        not_seen_7d = int(total_assets * random.uniform(0.02, 0.05))
        not_seen_7d_pct = round((not_seen_7d / total_assets) * 100, 1)
        not_seen_30d_pct = round((not_seen_30d / total_assets) * 100, 1)
        
        # Maintenance / PM Metrics
        pm_compliance_ytd = round(random.uniform(82, 96), 1)
        
        pm_due_30d = int(total_assets * random.uniform(0.04, 0.08))
        pm_due_60d = int(total_assets * random.uniform(0.06, 0.10))
        pm_due_90d = int(total_assets * random.uniform(0.08, 0.12))
        
        pm_overdue = int(total_assets * random.uniform(0.02, 0.05))
        pm_critical_overdue = int(pm_overdue * random.uniform(0.20, 0.40))
        
        # PM Completion Rate
        pm_completed = int(pm_due_30d * random.uniform(0.85, 0.98))
        pm_completion_rate = round((pm_completed / pm_due_30d) * 100, 1) if pm_due_30d > 0 else 100.0
        
        # Avg Days Late for PM
        avg_days_late = round(random.uniform(3, 12), 1)
        assets_late_pm = int(total_assets * random.uniform(0.03, 0.08))
        
        # In-Repair Rate
        in_repair_rate = round((in_repair / total_assets) * 100, 1)
        
        # Repeat Repairs (90 days)
        repeat_repairs_count = int(in_repair * random.uniform(0.10, 0.25))
        repeat_repairs_pct = round((repeat_repairs_count / total_assets) * 100, 1)
        
        # Lease Expiring
        lease_expiring_90d = int(total_assets * random.uniform(0.03, 0.07))
        lease_expiring_6m = int(total_assets * random.uniform(0.08, 0.14))
        lease_expiring_12m = int(total_assets * random.uniform(0.15, 0.25))
        lease_expiring_current = int(total_assets * random.uniform(0.01, 0.03))
        
        # Under-Utilized Pool
        under_utilized = int(total_assets * random.uniform(0.05, 0.12))
        under_utilized_pct = round((under_utilized / total_assets) * 100, 1)
        
        return {
            # System Overview
            'total_beds': total_beds,
            'assets_per_bed': assets_per_bed,
            'critical_assets_count': critical_assets_count,
            'critical_per_bed': critical_per_bed,
            'rfid_coverage': rfid_coverage,
            'actively_tracked': actively_tracked,
            'actively_tracked_pct': actively_tracked_pct,
            'scan_24h': scan_24h,
            'scan_72h': scan_72h,
            'scan_30d': scan_30d,
            'scan_24h_pct': scan_24h_pct,
            'scan_72h_pct': scan_72h_pct,
            'scan_30d_pct': scan_30d_pct,
            
            # Asset Portfolio
            'age_3y_or_less': age_3y_or_less,
            'age_3_7y': age_3_7y,
            'age_over_7y': age_over_7y,
            
            # Availability
            'available_now': available_now,
            'not_seen_7d': not_seen_7d,
            'not_seen_30d': not_seen_30d,
            'not_seen_7d_pct': not_seen_7d_pct,
            'not_seen_30d_pct': not_seen_30d_pct,
            
            # PM Metrics
            'pm_compliance_ytd': pm_compliance_ytd,
            'pm_due_30d': pm_due_30d,
            'pm_due_60d': pm_due_60d,
            'pm_due_90d': pm_due_90d,
            'pm_overdue': pm_overdue,
            'pm_critical_overdue': pm_critical_overdue,
            'pm_completion_rate': pm_completion_rate,
            'avg_days_late': avg_days_late,
            'assets_late_pm': assets_late_pm,
            
            # Repair Metrics
            'in_repair': in_repair,
            'in_repair_rate': in_repair_rate,
            'repeat_repairs_count': repeat_repairs_count,
            'repeat_repairs_pct': repeat_repairs_pct,
            
            # Lease Metrics
            'lease_expiring_current': lease_expiring_current,
            'lease_expiring_90d': lease_expiring_90d,
            'lease_expiring_6m': lease_expiring_6m,
            'lease_expiring_12m': lease_expiring_12m,
            
            # Under-Utilized
            'under_utilized': under_utilized,
            'under_utilized_pct': under_utilized_pct,
            
            # Base metrics
            'total_assets': total_assets
        }
    
    def get_lease_expiry_data(self, hospital_name):
        """Get lease expiry data for a specific hospital (dummy data with details)"""
        if not self.data or not self.data.get('raw_data'):
            return {'expiry_30': 0, 'expiry_60': 0, 'expiry_90': 0, 'assets_30': [], 'assets_60': [], 'assets_90': []}
        
        df = pd.DataFrame(self.data['raw_data'])
        
        # Find facility column
        facility_column = None
        for col in df.columns:
            if 'facility' in col.lower() or 'hospital' in col.lower():
                facility_column = col
                break
        
        if not facility_column:
            return {'expiry_30': 0, 'expiry_60': 0, 'expiry_90': 0, 'assets_30': [], 'assets_60': [], 'assets_90': []}
        
        # Find ownership column - only consider leased assets
        ownership_column = None
        for col in df.columns:
            if 'rented' in col.lower() or 'leased' in col.lower() or 'ownership' in col.lower():
                ownership_column = col
                break
        
        # Filter data for this hospital
        hospital_df = df[df[facility_column].astype(str) == str(hospital_name)]
        
        if hospital_df.empty:
            return {'expiry_30': 0, 'expiry_60': 0, 'expiry_90': 0, 'assets_30': [], 'assets_60': [], 'assets_90': []}
        
        # Filter for leased assets only
        if ownership_column:
            leased_df = hospital_df[hospital_df[ownership_column] != 'Owned'].copy()
        else:
            # If no ownership column, assume 20% are leased
            leased_df = hospital_df.sample(frac=0.2, random_state=hash(hospital_name) % (2**32)).copy()
        
        # Generate realistic lease expiry distribution
        import random
        from datetime import datetime, timedelta
        random.seed(hash(hospital_name) % (2**32))
        
        # Use at least 15% of total hospital assets as "leased" for demo purposes
        # This ensures we always have some data to show
        min_leased_assets = max(int(len(hospital_df) * 0.15), 10)
        
        if leased_df.empty or len(leased_df) < min_leased_assets:
            # Generate dummy leased assets from hospital data
            sample_size = min(min_leased_assets, len(hospital_df))
            leased_df = hospital_df.sample(n=sample_size, random_state=hash(hospital_name) % (2**32)).copy()
        
        if leased_df.empty:
            return {'expiry_30': 0, 'expiry_60': 0, 'expiry_90': 0, 'assets_30': [], 'assets_60': [], 'assets_90': []}
        
        total_leased = len(leased_df)
        
        # Distribute assets across expiry periods (5-10% in 0-30 days, 10-15% in 31-60, 15-20% in 61-90)
        expiry_30_count = max(int(total_leased * random.uniform(0.05, 0.10)), 1)
        expiry_60_count = max(int(total_leased * random.uniform(0.10, 0.15)), 2)
        expiry_90_count = max(int(total_leased * random.uniform(0.15, 0.20)), 3)
        
        # Ensure we don't exceed total leased assets
        total_expiring = expiry_30_count + expiry_60_count + expiry_90_count
        if total_expiring > total_leased:
            ratio = total_leased / total_expiring
            expiry_30_count = max(int(expiry_30_count * ratio), 1)
            expiry_60_count = max(int(expiry_60_count * ratio), 1)
            expiry_90_count = max(total_leased - expiry_30_count - expiry_60_count, 1)
        
        # Find relevant columns for asset details
        asset_id_col = None
        product_col = None
        department_col = None
        zone_col = None
        
        for col in leased_df.columns:
            col_lower = col.lower()
            if 'asset' in col_lower and 'id' in col_lower and not asset_id_col:
                asset_id_col = col
            elif 'product' in col_lower and not product_col:
                product_col = col
            elif 'department' in col_lower and not department_col:
                department_col = col
            elif 'zone' in col_lower and not zone_col:
                zone_col = col
        
        # Sample assets for each expiry period
        leased_indices = list(leased_df.index)
        random.shuffle(leased_indices)
        
        indices_30 = leased_indices[:expiry_30_count]
        indices_60 = leased_indices[expiry_30_count:expiry_30_count + expiry_60_count]
        indices_90 = leased_indices[expiry_30_count + expiry_60_count:expiry_30_count + expiry_60_count + expiry_90_count]
        
        def create_asset_list(indices, days_start, days_end):
            assets = []
            today = datetime.now()
            for idx in indices:
                row = leased_df.loc[idx]
                # Generate random expiry date within range
                days_to_expiry = random.randint(days_start, days_end)
                expiry_date = today + timedelta(days=days_to_expiry)
                
                asset = {
                    'asset_id': str(row[asset_id_col]) if asset_id_col and pd.notna(row[asset_id_col]) else f'Asset-{idx}',
                    'product': str(row[product_col]) if product_col and pd.notna(row[product_col]) else 'N/A',
                    'department': str(row[department_col]) if department_col and pd.notna(row[department_col]) else 'N/A',
                    'zone': str(row[zone_col]) if zone_col and pd.notna(row[zone_col]) else 'N/A',
                    'expiry_date': expiry_date.strftime('%Y-%m-%d'),
                    'days_to_expiry': days_to_expiry
                }
                assets.append(asset)
            
            # Sort by days to expiry
            assets.sort(key=lambda x: x['days_to_expiry'])
            return assets
        
        assets_30 = create_asset_list(indices_30, 1, 30)
        assets_60 = create_asset_list(indices_60, 31, 60)
        assets_90 = create_asset_list(indices_90, 61, 90)
        
        return {
            'expiry_30': expiry_30_count,
            'expiry_60': expiry_60_count,
            'expiry_90': expiry_90_count,
            'assets_30': assets_30,
            'assets_60': assets_60,
            'assets_90': assets_90,
            'total_leased': total_leased
        }

