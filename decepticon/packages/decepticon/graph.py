import os
from typing import Dict, Any, List
from neo4j import GraphDatabase

class Neo4jAttackGraph:
    """Persists attack-chain entities (hosts, ports, vulns, credentials) to Neo4j."""

    def __init__(self, uri: str = None, auth: tuple = None):
        uri = uri or os.getenv("NEO4J_URI", "bolt://neo4j:7687")
        username = os.getenv("NEO4J_USER", "neo4j")
        password = os.getenv("NEO4J_PASSWORD", "password123")
        self.driver = GraphDatabase.driver(uri, auth=(username, password))

    def close(self):
        self.driver.close()

    def add_target_host(self, ip: str, hostname: str = "", os_type: str = "") -> None:
        """Creates or updates a Target Host node in the attack graph."""
        query = """
        MERGE (h:Host {ip: $ip})
        SET h.hostname = $hostname, h.os_type = $os_type, h.updated_at = timestamp()
        RETURN h
        """
        with self.driver.session() as session:
            session.run(query, ip=ip, hostname=hostname, os_type=os_type)

    def add_open_port(self, ip: str, port: int, service: str, banner: str = "") -> None:
        """Links an open port service to a Target Host node."""
        query = """
        MATCH (h:Host {ip: $ip})
        MERGE (p:Port {number: $port, service: $service})
        SET p.banner = $banner
        MERGE (h)-[:HAS_PORT]->(p)
        """
        with self.driver.session() as session:
            session.run(query, ip=ip, port=port, service=service, banner=banner)

    def add_vulnerability(self, ip: str, cve: str, severity: str, description: str) -> None:
        """Attaches a discovered vulnerability node to a Host."""
        query = """
        MATCH (h:Host {ip: $ip})
        MERGE (v:Vulnerability {cve: $cve})
        SET v.severity = $severity, v.description = $description
        MERGE (h)-[:HAS_VULN]->(v)
        """
        with self.driver.session() as session:
            session.run(query, ip=ip, cve=cve, severity=severity, description=description)

    def add_credential(self, ip: str, username: str, secret: str, cred_type: str) -> None:
        """Records captured credentials linked to a target machine."""
        query = """
        MATCH (h:Host {ip: $ip})
        MERGE (c:Credential {username: $username, cred_type: $cred_type})
        SET c.secret = $secret
        MERGE (h)-[:LOOTED_CRED]->(c)
        """
        with self.driver.session() as session:
            session.run(query, ip=ip, username=username, secret=secret, cred_type=cred_type)

    def get_attack_surface(self, ip: str) -> Dict[str, Any]:
        """Queries full graph topology for an objective context window."""
        query = """
        MATCH (h:Host {ip: $ip})
        OPTIONAL MATCH (h)-[:HAS_PORT]->(p:Port)
        OPTIONAL MATCH (h)-[:HAS_VULN]->(v:Vulnerability)
        OPTIONAL MATCH (h)-[:LOOTED_CRED]->(c:Credential)
        RETURN h, collect(distinct p) as ports, collect(distinct v) as vulns, collect(distinct c) as creds
        """
        with self.driver.session() as session:
            result = session.run(query, ip=ip)
            record = result.single()
            if not record:
                return {}
            return {
                "host": dict(record["h"]),
                "ports": [dict(p) for p in record["ports"]],
                "vulns": [dict(v) for v in record["vulns"]],
                "creds": [dict(c) for c in record["creds"]]
            }
