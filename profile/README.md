# VulnSuite

**Vulnerability assessment, security operations and post-quantum cryptography readiness in one suite.**

VulnSuite brings security findings, host activity and cryptographic risk into a single view, with clear ownership and human approval before any containment action.

## Post-quantum readiness
- Finds quantum-vulnerable cryptography (RSA, ECDSA, ECDH, X25519, Ed25519, DH) in source code, live TLS endpoints and certificates
- Recognises the NIST standards ML-KEM (FIPS 203), ML-DSA (FIPS 204) and SLH-DSA (FIPS 205), including the pre-hash variants
- Checks endpoints for hybrid ML-KEM key exchange (X25519MLKEM768)
- Gives each asset a 0–100 readiness score, ranking assets that hold long-lived secrets first
- Exports a CycloneDX cryptographic bill of materials (CBOM) and can fail CI builds below a readiness threshold
- Applies the same standards to itself: ML-DSA-signed reports, ML-DSA API tokens and hybrid ML-KEM TLS

## Vulnerability assessment
- Code, dependencies, secrets, containers, Kubernetes, cloud, infrastructure-as-code, APIs and external attack surface
- Dependency reachability, which separates vulnerable code an application actually calls from code it never touches
- Attack-path graphs from the internet to crown-jewel assets
- Risk scoring that combines CVSS, exploit likelihood (EPSS), business criticality and exposure
- A fix agent that prepares remediation changes on a separate branch for human review

## Monitoring and response
- Windows and Linux host monitoring: process activity, known-bad file hashes and lateral-movement patterns
- WAF integration for web attack signals
- Containment that requires a second person's approval: file quarantine, host isolation and recovery
- A SOC console for hosts, incidents, assignments and a complete audit trail

## Compliance
- Findings mapped to the RBI Cyber Security Framework, with CERT-In incident reporting and audit-ready PDF reports

---

### Access
The VulnSuite repository is private. Read access is open to security and cryptography practitioners.

**[➜ Request access](https://github.com/Vulnsuite-org/.github/issues/new?template=request-access.yml)**: fill in a short form while signed in to GitHub, and the invite goes to that account. You can also message the maintainer on LinkedIn with your GitHub username.

Deployment requires environment-specific staging and validation.
