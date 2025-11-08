"""
WebSocket test client for real-time updates
Run this to see live transactions and alerts
"""

import asyncio
import websockets
import json
from datetime import datetime

async def listen_to_updates():
    uri = "ws://127.0.0.1:8000/ws"
    
    print("=" * 70)
    print("🔌 Real-Time Financial Dashboard - WebSocket Client")
    print("=" * 70)
    print(f"Connecting to {uri}...")
    print()
    
    try:
        async with websockets.connect(uri) as websocket:
            print("✅ Connected! Listening for real-time updates...")
            print("   (Press Ctrl+C to stop)")
            print("=" * 70)
            print()
            
            # Counter for statistics
            transaction_count = 0
            alert_count = 0
            
            while True:
                try:
                    message = await websocket.recv()
                    data = json.loads(message)
                    
                    msg_type = data.get('type', 'unknown')
                    
                    if msg_type == 'connection':
                        print(f"💬 {data.get('message')}")
                        print()
                    
                    elif msg_type == 'transaction':
                        transaction_count += 1
                        txn = data['data']
                        timestamp = datetime.fromisoformat(txn['timestamp']).strftime('%H:%M:%S')
                        
                        emoji = "💵" if txn['transaction_type'] == 'income' else "💸"
                        
                        print(f"{emoji} [{timestamp}] {txn['business_name']}")
                        print(f"   Type: {txn['transaction_type'].upper()}")
                        print(f"   Amount: ${txn['amount']:,.2f}")
                        print(f"   Category: {txn['category']}")
                        print(f"   Merchant: {txn['merchant']}")
                        print(f"   Balance: ${txn['account_balance']:,.2f}")
                        print()
                    
                    elif msg_type == 'alert':
                        alert_count += 1
                        alert = data['data']
                        timestamp = datetime.fromisoformat(alert['detected_at']).strftime('%H:%M:%S')
                        
                        # Severity emoji
                        severity_emoji = {
                            'low': '🔵',
                            'medium': '🟡',
                            'high': '🟠',
                            'critical': '🔴'
                        }.get(alert['severity'], '⚪')
                        
                        print(f"{severity_emoji} ALERT [{timestamp}] - {alert['severity'].upper()}")
                        print(f"   Business: {alert['business_name']}")
                        print(f"   Type: {alert['alert_type']}")
                        print(f"   Title: {alert['title']}")
                        print(f"   Description: {alert['description']}")
                        if alert.get('recommended_action'):
                            print(f"   💡 Action: {alert['recommended_action']}")
                        print()
                    
                    # Print statistics every 10 messages
                    if (transaction_count + alert_count) % 10 == 0:
                        print(f"📊 Statistics: {transaction_count} transactions, {alert_count} alerts received")
                        print()
                
                except websockets.exceptions.ConnectionClosed:
                    print("❌ Connection closed by server")
                    break
                except json.JSONDecodeError:
                    print(f"⚠️  Received non-JSON message: {message}")
                except KeyboardInterrupt:
                    raise
    
    except websockets.exceptions.WebSocketException as e:
        print(f"❌ WebSocket error: {e}")
        print("\nMake sure the server is running:")
        print("  python main.py")
    except KeyboardInterrupt:
        print("\n")
        print("=" * 70)
        print("👋 Disconnected")
        print(f"📊 Final Statistics: {transaction_count} transactions, {alert_count} alerts")
        print("=" * 70)
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    asyncio.run(listen_to_updates())
