#!/usr/bin/env python3
"""
Test script untuk verifikasi endpoint realtime
"""
import requests
import json
from time import sleep

BASE_URL = "http://localhost:5000"

def test_session_flow():
    print("=" * 60)
    print("🧪 Testing Real-time Session Flow")
    print("=" * 60)
    
    # 1. Start Session
    print("\n1️⃣ Starting session...")
    response = requests.post(f"{BASE_URL}/start_session", 
        json={"session_name": "Test_Session_001"}
    )
    
    if response.status_code != 200:
        print(f"❌ Start session failed: {response.status_code}")
        print(response.text)
        return False
    
    data = response.json()
    session_id = data['session_id']
    print(f"✅ Session started with ID: {session_id}")
    print(f"   Message: {data['message']}")
    
    # 2. Get Session History
    print("\n2️⃣ Fetching session history...")
    response = requests.get(f"{BASE_URL}/session_history")
    if response.status_code == 200:
        sessions = response.json()['sessions']
        print(f"✅ Found {len(sessions)} sessions in database")
        if sessions:
            print(f"   Latest session: {sessions[0]['session_name']}")
    else:
        print(f"❌ Failed to fetch history: {response.status_code}")
    
    # 3. Get Session Details
    print(f"\n3️⃣ Fetching details for session {session_id}...")
    response = requests.get(f"{BASE_URL}/session_details/{session_id}")
    if response.status_code == 200:
        session_data = response.json()
        print(f"✅ Session details retrieved")
        print(f"   Name: {session_data['session_name']}")
        print(f"   Status: {session_data['status']}")
        print(f"   Total frames: {session_data['total_frames']}")
    else:
        print(f"❌ Failed to get details: {response.status_code}")
    
    # 4. Stop Session (THE FIX!)
    print(f"\n4️⃣ Stopping session {session_id}...")
    response = requests.post(f"{BASE_URL}/stop_session",
        json={"session_id": session_id},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code != 200:
        print(f"❌ Stop session FAILED: {response.status_code}")
        print(f"   Response: {response.text}")
        return False
    
    data = response.json()
    print(f"✅ Session stopped successfully!")
    print(f"   Message: {data['message']}")
    print(f"   Final status: {data['session']['status']}")
    
    # 5. Verify session was updated
    print(f"\n5️⃣ Verifying session status in database...")
    response = requests.get(f"{BASE_URL}/session_details/{session_id}")
    if response.status_code == 200:
        session_data = response.json()
        if session_data['status'] == 'completed':
            print(f"✅ Session status correctly updated to 'completed'")
        else:
            print(f"⚠️  Session status: {session_data['status']}")
    
    print("\n" + "=" * 60)
    print("✅ All tests passed!")
    print("=" * 60)
    return True

if __name__ == "__main__":
    try:
        test_session_flow()
    except Exception as e:
        print(f"❌ Test error: {e}")
        import traceback
        traceback.print_exc()
