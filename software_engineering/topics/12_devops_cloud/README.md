# Topic 12 — DevOps, Containers, Kubernetes, and Cloud

## Goal

Package an application reproducibly, automate quality checks, and deploy it safely to Azure, AWS, or Google Cloud (GCP). Learn portable deployment principles first, then map them to provider-specific services.

## Delivery pipeline

```text
commit -> lint/typecheck/tests -> build immutable image -> scan -> publish
       -> deploy to test -> smoke/integration checks -> approve -> production
       -> monitor -> rollback or roll forward
```

Build once and promote the same artifact between environments. Avoid rebuilding a different image for production from a mutable branch.

## Docker fundamentals

- **Image:** immutable template containing application files and runtime dependencies.
- **Container:** running instance of an image with process, filesystem, network, and resource limits.
- **Layer:** cached build step; stable dependency layers should precede frequently changing source layers.
- **Volume:** persistent or shared data mounted into a container.
- **Compose:** local multi-service orchestration, useful for an API + database + worker.

Example multi-stage Python image:

```dockerfile
FROM python:3.12-slim AS runtime
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
USER 10001
EXPOSE 8000
CMD ["python", "-m", "src.server"]
```

In a real production image, pin dependencies, use a lockfile, add a health/readiness check appropriate to the runtime, run as non-root, keep secrets out of build args/layers, and scan the final image. The example is illustrative; it does not include every production-hardening decision.

## Kubernetes concepts

- **Pod:** smallest schedulable unit, usually one application container plus tightly coupled helpers.
- **Deployment:** declares desired replicas and performs rolling updates.
- **Service:** stable network identity/load-balancing for pods.
- **ConfigMap:** non-secret configuration.
- **Secret:** sensitive configuration; still needs encryption, access control, and safe delivery.
- **Ingress/Gateway:** routes external HTTP traffic into a cluster.
- **Probe:** liveness checks process health; readiness decides whether it should receive traffic.
- **HPA:** changes replica count based on metrics; requires sensible resource requests/limits.

Example relationship:

```text
Ingress -> Service -> Deployment (3 API pods)
                         |
                         +-> readiness/liveness probes
                         +-> resource requests/limits
                         +-> ConfigMap and secret references
```

Kubernetes is an orchestration system, not a requirement for every app. A managed application/container service can be simpler for a small team.

## Cloud service mapping

Names and features change; compare current provider docs and regional availability.

| Capability | Azure example | AWS example | GCP example |
|---|---|---|---|
| Container registry | Azure Container Registry | Amazon ECR | Artifact Registry |
| Managed Kubernetes | AKS | EKS | GKE |
| Serverless containers/apps | Azure Container Apps / App Service | App Runner / ECS Fargate | Cloud Run |
| Managed relational database | Azure Database for PostgreSQL | Amazon RDS for PostgreSQL | Cloud SQL for PostgreSQL |
| Object storage | Blob Storage | S3 | Cloud Storage |
| Identity/workload access | Entra ID / managed identity | IAM roles / task roles | IAM / service accounts |
| Logs and metrics | Azure Monitor | CloudWatch | Cloud Monitoring |
| Secret storage | Key Vault | Secrets Manager / Parameter Store | Secret Manager |

Choose based on workload, team skills, compliance, availability, cost, and operational needs—not a feature checklist alone.

## Infrastructure and configuration

- Keep infrastructure definitions versioned (Bicep/ARM, Terraform, CloudFormation, or provider-native alternatives).
- Separate dev/test/prod values; never commit production secrets.
- Use workload identity/managed identity rather than long-lived credentials where available.
- Apply least privilege to runtime identities.
- Define budgets, quotas, and cleanup/teardown steps before creating resources.
- Review data residency, retention, backup, network exposure, and encryption.

## Deployment safety

Use health/readiness checks, backward-compatible database migrations, and a rollback plan. A rolling deployment can run old and new application versions at once, so schema changes often need an expand/contract sequence:

1. Add a nullable/backward-compatible field.
2. Deploy code that can read old and new formats.
3. Backfill data.
4. Switch writes/reads.
5. Remove the old field in a later release.

For high-risk changes, use canary or blue/green rollout and monitor error rate/latency before full promotion.

## Practice

Containerize the task API from Topic 11 and 16:

1. Build a small image and run it as a non-root user.
2. Start API + PostgreSQL locally with Compose and a persistent volume.
3. Add a health endpoint and readiness behavior.
4. Create a CI pipeline that runs tests and builds/scans the image.
5. Write one deployment plan for Azure Container Apps, AWS App Runner, or GCP Cloud Run.
6. Document identity, secret handling, database migration, cost controls, and teardown.

Optional: deploy to a managed Kubernetes service only after the simple managed-container path is understood.

## Self-check

1. What is the difference between an image and a container?
2. What does readiness control that liveness does not?
3. Why should containers run as non-root?
4. How would you prevent a secret from being copied into an image layer?
5. When would a managed container service be preferable to Kubernetes?
6. What rollback concerns arise when a database schema changes?
