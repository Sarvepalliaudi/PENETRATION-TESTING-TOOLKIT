"""
PENETRATION TESTING TOOLKIT - WEB VERSION
Flask web interface for the toolkit
"""

from flask import Flask, render_template, request, jsonify
from toolkit import PenetrationTestingToolkit
import threading
from datetime import datetime

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Storage for test results
test_results = {}
test_status = {}


def run_test_background(test_id, target, port_range):
    """Run test in background thread"""
    try:
        test_status[test_id] = {'status': 'running', 'progress': 'Initializing...', 'stage': 0}
        
        toolkit = PenetrationTestingToolkit()
        toolkit.results = {
            'reconnaissance': {},
            'scanning': {},
            'vulnerabilities': [],
            'exploitation': {},
            'reporting': {}
        }
        
        # Stage 1: Reconnaissance
        try:
            test_status[test_id] = {'status': 'running', 'progress': 'Stage 1: Reconnaissance...', 'stage': 1}
            recon = toolkit.stage_1_reconnaissance(target)
            if recon:
                toolkit.results['reconnaissance'] = recon
            else:
                toolkit.results['reconnaissance'] = {}
        except Exception as e:
            toolkit.results['reconnaissance'] = {'error': str(e)}
        
        # Stage 2: Scanning
        try:
            test_status[test_id] = {'status': 'running', 'progress': 'Stage 2: Scanning ports...', 'stage': 2}
            ports = toolkit.stage_2_scanning(target, port_range)
            if ports:
                toolkit.results['scanning'] = ports
            else:
                toolkit.results['scanning'] = {}
        except Exception as e:
            toolkit.results['scanning'] = {'error': str(e)}
        
        # Stage 3: Vulnerability Assessment
        try:
            test_status[test_id] = {'status': 'running', 'progress': 'Stage 3: Vulnerability assessment...', 'stage': 3}
            vulns = toolkit.stage_3_vulnerability_assessment(target)
            if vulns:
                toolkit.results['vulnerabilities'] = vulns if isinstance(vulns, list) else list(vulns)
            else:
                toolkit.results['vulnerabilities'] = []
        except Exception as e:
            toolkit.results['vulnerabilities'] = []
        
        # Stage 4: Exploitation
        try:
            test_status[test_id] = {'status': 'running', 'progress': 'Stage 4: Exploitation simulation...', 'stage': 4}
            exploits = toolkit.stage_4_exploitation(target)
            if exploits:
                toolkit.results['exploitation'] = exploits
            else:
                toolkit.results['exploitation'] = {}
        except Exception as e:
            toolkit.results['exploitation'] = {'error': str(e)}
        
        # Stage 5: Reporting
        try:
            test_status[test_id] = {'status': 'running', 'progress': 'Stage 5: Generating report...', 'stage': 5}
            report = toolkit.stage_5_reporting()
            toolkit.results['reporting'] = report if isinstance(report, dict) else {'status': 'generated'}
        except Exception as e:
            toolkit.results['reporting'] = {'error': str(e)}
        
        # Store results
        test_results[test_id] = toolkit.results
        test_status[test_id] = {'status': 'completed', 'progress': 'Test complete', 'stage': 5}
        
    except Exception as e:
        import traceback
        test_status[test_id] = {'status': 'error', 'progress': str(e), 'error': traceback.format_exc()}


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/api/test', methods=['POST'])
def start_test():
    """Start a test"""
    data = request.json
    target = data.get('target', 'localhost')
    port_range = data.get('port_range', '1-1000')
    
    if not target:
        return jsonify({'error': 'Target is required'}), 400
    
    # Generate test ID
    test_id = datetime.now().strftime('%Y%m%d%H%M%S%f')
    
    # Start background thread
    test_status[test_id] = {'status': 'running', 'progress': 'Starting...', 'stage': 0}
    thread = threading.Thread(target=run_test_background, args=(test_id, target, port_range))
    thread.daemon = True
    thread.start()
    
    return jsonify({'test_id': test_id, 'status': 'started'})


@app.route('/api/status/<test_id>')
def get_status(test_id):
    """Get test status"""
    if test_id not in test_status:
        return jsonify({'error': 'Test not found'}), 404
    
    return jsonify(test_status[test_id])


@app.route('/api/results/<test_id>')
def get_results(test_id):
    """Get test results"""
    if test_id not in test_results:
        return jsonify({'error': 'Results not found'}), 404
    
    return jsonify(test_results[test_id])


@app.route('/api/info')
def get_info():
    """Get toolkit info"""
    return jsonify({
        'name': 'Penetration Testing Toolkit',
        'version': '1.0',
        'stages': ['Reconnaissance', 'Scanning', 'Vulnerability Assessment', 'Exploitation', 'Reporting']
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
