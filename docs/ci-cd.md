# CI/CD Design

## Pull Request Checks

- Ruff lint
- Black formatting check
- PyTest unit and API tests
- Gitleaks secret scanning
- Trivy filesystem and IaC scanning
- Docker build validation
- Trivy image scanning
- CodeQL security analysis
- Dependency Review

## Main Branch Release

- Extract release version
- Build Docker image
- Scan image before publishing
- Optionally authenticate to AWS using GitHub OIDC
- Push image to Amazon ECR
- Upload release metadata artifacts

## Jenkins Support

A Jenkinsfile is included to show equivalent pipeline thinking for organizations using Jenkins.
