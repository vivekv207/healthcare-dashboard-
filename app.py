from flask import Flask, render_template, jsonify, redirect, url_for, request
import os
from werkzeug.utils import secure_filename
from data_processor import DataProcessor

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize data processor
data_processor = DataProcessor()
# Updated to use get_executive_metrics method

@app.route('/')
def index():
    """Redirect to executive dashboard"""
    return redirect(url_for('executive_dashboard'))

@app.route('/executive')
def executive_dashboard():
    """Executive dashboard page"""
    data_info = data_processor.get_data_info()
    return render_template('index.html', data_info=data_info)

@app.route('/operational')
def operational_dashboard():
    """Operational dashboard page"""
    data_info = data_processor.get_data_info()
    return render_template('operational.html', data_info=data_info)

@app.route('/hospitals-list')
def hospitals_list():
    """Hospitals list page"""
    hospitals = data_processor.get_hospitals_list()
    return render_template('hospitals_list.html', hospitals=hospitals)

@app.route('/assets-list')
def assets_list():
    """Assets list page"""
    assets = data_processor.get_assets_list()
    return render_template('assets_list.html', assets=assets)

@app.route('/departments-list')
def departments_list():
    """Departments list page"""
    departments = data_processor.get_departments_list()
    return render_template('departments_list.html', departments=departments)

@app.route('/owned-assets-list')
def owned_assets_list():
    """Owned assets list page"""
    owned_assets = data_processor.get_owned_assets_list()
    return render_template('owned_assets_list.html', assets=owned_assets)

@app.route('/leased-assets-list')
def leased_assets_list():
    """Leased assets list page"""
    leased_assets = data_processor.get_leased_assets_list()
    return render_template('leased_assets_list.html', assets=leased_assets)

@app.route('/hospitals-dashboard')
def hospitals_dashboard():
    """Hospitals dashboard page"""
    data_info = data_processor.get_data_info()
    return render_template('hospitals_dashboard.html', data_info=data_info)

@app.route('/assets-dashboard')
def assets_dashboard():
    """Assets dashboard page"""
    data_info = data_processor.get_data_info()
    return render_template('assets_dashboard.html', data_info=data_info)

@app.route('/departments-dashboard')
def departments_dashboard():
    """Departments dashboard page"""
    data_info = data_processor.get_data_info()
    return render_template('departments_dashboard.html', data_info=data_info)

@app.route('/owned-assets-dashboard')
def owned_assets_dashboard():
    """Owned assets dashboard page"""
    data_info = data_processor.get_data_info()
    return render_template('owned_assets_dashboard.html', data_info=data_info)

@app.route('/leased-assets-dashboard')
def leased_assets_dashboard():
    """Leased assets dashboard page"""
    data_info = data_processor.get_data_info()
    return render_template('leased_assets_dashboard.html', data_info=data_info)

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle Excel file upload"""
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'success': False, 'message': 'No file selected'}), 400
    
    if file and file.filename.endswith(('.xlsx', '.xls')):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process the file
        success, message = data_processor.process_excel(filepath)
        
        # Clean up uploaded file
        try:
            os.remove(filepath)
        except:
            pass
        
        if success:
            return jsonify({
                'success': True, 
                'message': message,
                'data_info': data_processor.get_data_info()
            })
        else:
            return jsonify({'success': False, 'message': message}), 400
    
    return jsonify({'success': False, 'message': 'Invalid file format. Please upload .xlsx or .xls file'}), 400

@app.route('/api/data')
def get_data():
    """API endpoint for dashboard data"""
    # Get data from processor if available
    if data_processor.data:
        return jsonify({
            'success': True,
            'data': data_processor.data
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/operational-data')
def get_operational_data():
    """API endpoint for operational dashboard data"""
    metrics = data_processor.get_operational_metrics()
    
    data = {
        'metrics': {
            'total_records': metrics.get('total_records', 0),
            'categories': metrics.get('total_categories', 0),
            'completeness': metrics.get('data_completeness', 0),
            'avg_value': metrics.get('avg_value', 0)
        }
    }
    return jsonify(data)

@app.route('/api/charts')
def get_charts():
    """API endpoint for chart data"""
    charts = data_processor.get_charts()
    return jsonify({'charts': charts})

@app.route('/api/data-info')
def get_data_info():
    """API endpoint for data info"""
    info = data_processor.get_data_info()
    return jsonify({'info': info})

@app.route('/api/executive-metrics')
def get_executive_metrics():
    """API endpoint for executive dashboard metrics"""
    if data_processor.data:
        metrics = data_processor.get_executive_metrics()
        return jsonify({
            'success': True,
            'metrics': metrics
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/hospitals-dashboard/asset-categories')
def get_hospitals_asset_categories():
    """API endpoint for asset categories data in hospitals dashboard"""
    if data_processor.data:
        categories_data = data_processor.get_asset_categories_data()
        return jsonify({
            'success': True,
            'data': categories_data
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/hospitals-dashboard/hospitals-list')
def get_hospitals_dropdown_data():
    """API endpoint for hospitals dropdown"""
    if data_processor.data:
        hospitals = data_processor.get_hospitals_dropdown()
        return jsonify({
            'success': True,
            'hospitals': hospitals
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/hospitals-dashboard/hospital-kpis/<hospital_name>')
def get_hospital_kpis_data(hospital_name):
    """API endpoint for specific hospital KPIs"""
    if data_processor.data:
        kpis = data_processor.get_hospital_kpis(hospital_name)
        if kpis:
            return jsonify({
                'success': True,
                'kpis': kpis
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Hospital not found'
            })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/hospitals-dashboard/hospital-zones/<hospital_name>')
def get_hospital_zones_data(hospital_name):
    """API endpoint for hospital zone distribution chart"""
    if data_processor.data:
        zones_data = data_processor.get_hospital_zones_chart_data(hospital_name)
        return jsonify({
            'success': True,
            'data': zones_data
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/hospitals-dashboard/repair-status/<hospital_name>')
def get_hospital_repair_status(hospital_name):
    """API endpoint for hospital repair status chart"""
    if data_processor.data:
        repair_data = data_processor.get_hospital_repair_status(hospital_name)
        return jsonify({
            'success': True,
            'data': repair_data
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/assets-dashboard/pm-due')
def get_pm_due_data():
    """API endpoint for PM due by hospital with pagination"""
    if data_processor.data:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        pm_data = data_processor.get_pm_due_by_hospital(page=page, per_page=per_page)
        return jsonify({
            'success': True,
            'data': pm_data
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/hospitals-dashboard/lease-expiry/<hospital_name>')
def get_lease_expiry_data(hospital_name):
    """API endpoint for lease expiry data for a specific hospital"""
    if data_processor.data:
        expiry_data = data_processor.get_lease_expiry_data(hospital_name)
        return jsonify({
            'success': True,
            'data': expiry_data
        })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

@app.route('/api/hospitals-dashboard/comprehensive-kpis/<hospital_name>')
def get_comprehensive_hospital_kpis(hospital_name):
    """API endpoint for comprehensive KPIs for a specific hospital"""
    if data_processor.data:
        kpis = data_processor.get_comprehensive_hospital_kpis(hospital_name)
        if kpis:
            return jsonify({
                'success': True,
                'kpis': kpis
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Hospital not found'
            })
    else:
        return jsonify({
            'success': False,
            'message': 'No data uploaded yet'
        })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

