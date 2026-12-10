# Outreach Consent Event Auditor | Privacy Review

**GOVIND AI LABS — Govind Singh Kushwah**

Audit fictional outreach consent and withdrawal event traces for sends without active recorded consent.

Independent AI-assisted Python 3.10+ standard-library prototype. No upstream source, data, model weights or assets copied. No external services.

## Run

```sh
python consent_audit.py examples/input.json
python -m unittest discover -s tests -v
```

## Evidence

11 local unit tests passed on Python 3.13.5. Synthetic CLI fixture executed successfully. See TEST_REPORT.txt and examples/output.json. Remote CI not executed.

## Scope and limitations

A deterministic synthetic policy check, not a legal compliance determination or proof of valid consent. Does not send messages. No real contact details; missing or forged events are outside scope.

## Research references and license

- [mautic/mautic](https://github.com/mautic/mautic) — reported license: NOASSERTION; conceptual research reference only.
- [andrew-shwetzer/recruiter-plugin](https://github.com/andrew-shwetzer/recruiter-plugin) — reported license: not reported; conceptual research reference only.
- [sankhla2/LinkedIn-Sourcing-Agent](https://github.com/sankhla2/LinkedIn-Sourcing-Agent) — reported license: not reported; conceptual research reference only.

Original contribution: MIT, as authorized by the repository owner. Upstream licenses and attribution remain unchanged.


## Discoverability

Audit fictional outreach event logs for sends without active recorded consent, including withdrawal events. Offline review, not legal compliance certification.

Topics: consent-management, outreach, privacy, audit, python, privacy-by-design, consent-audit, data-governance, responsible-automation, govind-ai-labs, open-source.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
