"""Cybersecurity Multi-Agent System - Main Entry Point with LangGraph"""
import argparse
import json
import logging
from datetime import datetime
from pathlib import Path

try:
    from coordinator_langgraph import LangGraphCoordinator
    LANGGRAPH_AVAILABLE = True
except ImportError:
    LANGGRAPH_AVAILABLE = False
    print("Warning: LangGraph not available. Install with: pip install langgraph")

def setup_logging(level: str = "INFO") -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

def load_config(config_path: str) -> dict:
    if Path(config_path).exists():
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}

def demo_langgraph_workflow(coordinator: LangGraphCoordinator) -> None:
    print("\n" + "="*60)
    print("LANGGRAPH WORKFLOW DEMONSTRATION")
    print("="*60)
    
    log_entries = [
        "2024-01-15 10:23:45 Failed password for user admin from 192.168.1.100",
        "2024-01-15 10:23:46 Failed password for user admin from 192.168.1.100",
        "2024-01-15 10:23:47 Failed password for user admin from 192.168.1.100",
        "2024-01-15 10:24:00 SELECT * FROM users WHERE id=1 OR 1=1--",
    ]
    
    system_info = {
        "software": {"web_server": "Apache 2.0.0"},
        "configuration": {"debug_mode": True},
        "password_policy": {"password_length": 8}
    }
    
    indicators = [
        {"ip_address": "192.168.100.50", "context": {"source": "firewall"}}
    ]
    
    print("\nProcessing security event through LangGraph workflow...")
    print(f"  - {len(log_entries)} log entries")
    print(f"  - System info provided")
    print(f"  - {len(indicators)} threat indicators")
    
    if hasattr(coordinator, 'process_security_event'):
        result = coordinator.process_security_event(
            log_entries=log_entries,
            system_info=system_info,
            indicators=indicators
        )
        
        print("\n" + "="*60)
        print("WORKFLOW RESULTS")
        print("="*60)
        print(f"\nWorkflow completed: {result.get('workflow_complete', False)}")
        print(f"Current step: {result.get('current_step', 'unknown')}")
        
        print(f"\nAlerts Generated:")
        print(f"  - Log alerts: {len(result.get('log_alerts', []))}")
        print(f"  - Threat alerts: {len(result.get('threat_alerts', []))}")
        print(f"  - Vulnerability alerts: {len(result.get('vulnerability_alerts', []))}")
        print(f"  - Policy alerts: {len(result.get('policy_alerts', []))}")
        
        print(f"\nIncidents Created: {len(result.get('incidents', []))}")
        
        correlation = result.get('correlation_results', {})
        if correlation:
            print(f"\nCorrelation Summary:")
            print(f"  - Total alerts: {correlation.get('total_alerts', 0)}")
            print(f"  - Incidents created: {correlation.get('incidents_created', 0)}")
            
            alerts_by_type = correlation.get('alerts_by_type', {})
            if alerts_by_type:
                print(f"\nAlerts by Type:")
                for alert_type, count in alerts_by_type.items():
                    print(f"  - {alert_type}: {count}")
    else:
        print("LangGraph workflow not available.")

def main():
    parser = argparse.ArgumentParser(description="Cybersecurity Multi-Agent System with LangGraph")
    parser.add_argument("--config", type=str, default="config.json", help="Configuration file path")
    parser.add_argument("--log-level", type=str, default="INFO", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    parser.add_argument("--demo", action="store_true", help="Run LangGraph workflow demonstration")
    
    args = parser.parse_args()
    setup_logging(args.log_level)
    config = load_config(args.config)
    
    if not LANGGRAPH_AVAILABLE:
        print("ERROR: LangGraph is required. Install with: pip install langgraph")
        return
    
    coordinator = LangGraphCoordinator(config)
    
    if args.demo:
        coordinator.start_monitoring()
        demo_langgraph_workflow(coordinator)
        
        print("\n" + "="*60)
        print("SYSTEM STATUS")
        print("="*60)
        status = coordinator.get_system_status()
        print(f"\nTotal alerts: {status['total_alerts']}")
        print(f"Alerts by severity: {status['alerts_by_severity']}")
        print(f"Framework: {status.get('framework', 'Basic')}")
        print(f"Workflows executed: {status.get('workflows_executed', 0)}")
        
        coordinator.stop_monitoring()
    else:
        print("Cybersecurity Multi-Agent System initialized")
        print("Use --demo to run LangGraph workflow demonstration")

if __name__ == "__main__":
    main()

