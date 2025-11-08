"""
Test script to verify the financial dashboard setup
Run this after starting the server to test basic functionality
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_health():
    """Test health endpoint"""
    print("🏥 Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_businesses():
    """Test businesses endpoint"""
    print("🏢 Testing businesses endpoint...")
    response = requests.get(f"{BASE_URL}/api/v1/businesses")
    data = response.json()
    print(f"Status: {response.status_code}")
    print(f"Found {data['count']} businesses:")
    for biz in data['businesses']:
        print(f"  - {biz['business_name']} ({biz['business_id']})")
    print()

def test_dashboard(business_id="BUS001"):
    """Test dashboard analytics"""
    print(f"📊 Testing dashboard for {business_id}...")
    response = requests.get(f"{BASE_URL}/api/v1/analytics/dashboard/{business_id}")
    print(f"Status: {response.status_code}")
    print(f"Dashboard Stats:\n{json.dumps(response.json(), indent=2)}\n")

def test_transactions(business_id="BUS001"):
    """Test transactions endpoint"""
    print(f"💰 Testing transactions for {business_id}...")
    response = requests.get(f"{BASE_URL}/api/v1/transactions?business_id={business_id}&limit=5")
    data = response.json()
    print(f"Status: {response.status_code}")
    print(f"Recent transactions: {len(data)}")
    for txn in data[:3]:
        print(f"  - {txn['transaction_type']}: ${txn['amount']} ({txn['category']})")
    print()

def test_alerts(business_id="BUS001"):
    """Test alerts endpoint"""
    print(f"⚠️  Testing alerts for {business_id}...")
    response = requests.get(f"{BASE_URL}/api/v1/alerts?business_id={business_id}&limit=5")
    data = response.json()
    print(f"Status: {response.status_code}")
    print(f"Recent alerts: {len(data)}")
    for alert in data[:3]:
        print(f"  - [{alert['severity'].upper()}] {alert['title']}")
    print()

def test_cash_flow(business_id="BUS001"):
    """Test cash flow trend"""
    print(f"📈 Testing cash flow trend for {business_id}...")
    response = requests.get(f"{BASE_URL}/api/v1/analytics/cash-flow/{business_id}?days=7")
    data = response.json()
    print(f"Status: {response.status_code}")
    print(f"Cash flow data points: {len(data['data'])}")
    if data['data']:
        latest = data['data'][-1]
        print(f"Latest: Income=${latest['income']:.2f}, Expenses=${latest['expenses']:.2f}, Net=${latest['net_flow']:.2f}")
    print()

if __name__ == "__main__":
    print("=" * 60)
    print("🧪 Financial Dashboard API Test Suite")
    print("=" * 60)
    print()
    
    try:
        # Run tests
        test_health()
        test_businesses()
        test_dashboard()
        test_transactions()
        test_alerts()
        test_cash_flow()
        
        print("=" * 60)
        print("✅ All tests completed!")
        print("=" * 60)
        print("\n📝 Next steps:")
        print("1. Open http://127.0.0.1:8000/docs for API documentation")
        print("2. Connect WebSocket at ws://127.0.0.1:8000/ws")
        print("3. Watch for real-time transactions every 5 seconds")
        
    except requests.exceptions.ConnectionError:
        print("❌ ERROR: Could not connect to server!")
        print("Make sure the server is running: python main.py")
    except Exception as e:
        print(f"❌ ERROR: {e}")
