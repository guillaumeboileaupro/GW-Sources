---
name: gw-sources-domain-development
description: Develop and qualify GW-Sources interfaces and domain functionality.
---

# Domain development

Detector-independent astrophysical waveform and population model interfaces.

Read SPECIFICATIONS.md and ARCHITECTURE.md. Identify the interface and fixture affected by the task, implement the smallest complete change, test valid inputs and invalid boundaries, then document numerical or resource evidence when relevant. Run the repository checks in AGENTS.md.

## Domain workflow

Own detector-neutral source parameters, waveform contracts and population interfaces. DWDs and EMRIs own their specialized populations, while LISA-Source and ET-Source own detector projections.

Use the implementation checkpoint in TODO.md and its acceptance evidence in DEV_PLAN.md. Establish a minimal independent fixture, then implement the selected capability. For computational changes, measure precision, memory and runtime on representative inputs. Keep documentation and test status synchronized.
