# Architecture and Design Rationale

## Design decisions

### 1. Azure-native identity
Using Microsoft Entra ID and Workload Identity is a stronger security model than embedding static credentials in applications. It improves auditability and aligns well with enterprise IAM practices.

### 2. Namespace-scoped RBAC
The RBAC model is designed around least privilege. Application workloads are restricted to the namespaces they own, rather than receiving broad cluster-wide permissions.

### 3. Security hardening
Pod Security Standards, NetworkPolicy, and restricted security contexts reduce attack surface and align with modern Kubernetes security guidance.

### 4. Security observability
Azure Monitor and Defender for Cloud provide the telemetry and posture visibility needed for ongoing security operations.
