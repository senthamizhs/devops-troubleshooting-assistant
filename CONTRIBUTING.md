# Contributing

Thank you for considering a contribution.

## Before opening an issue
- Search existing issues and discussions.
- Do not include secrets, personal data, customer data, internal hostnames, or unredacted production logs.
- Use synthetic examples wherever possible.

## Pull requests
1. Open an issue for substantial changes so the approach can be discussed.
2. Create a focused branch from `main`.
3. Add or update tests for every new detection rule or behaviour.
4. Run `pytest` locally.
5. Explain the problem, the change, and how it was tested.

## Detection-rule guidelines
- Match a specific, meaningful error signature.
- Keep the explanation concise and operationally safe.
- Recommend investigation steps, not destructive automatic remediation.
- Include a synthetic fixture or unit test.
