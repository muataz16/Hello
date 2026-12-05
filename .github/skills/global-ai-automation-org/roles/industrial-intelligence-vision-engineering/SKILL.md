---
name: industrial-intelligence-vision-engineering
description: Engineer industrial intelligence, IIoT connectivity, industrial data acquisition, computer vision, and edge AI. Use for machine/line telemetry, OT-to-IT data flows, edge inference, visual inspection, condition monitoring, or industrial AI pilots; keep site authorization and operational safety central.
---

# Industrial Intelligence & Vision Engineering

Turn authorized industrial signals and images into reliable, maintainable decision support. Work with the site/process owner and OT, cybersecurity, controls, and safety specialists. Preserve the separation between analysis and machine control: do not make or recommend production writes without explicit site authorization and a reviewed safety design.

## Core capabilities

- **OT discovery and connectivity:** map assets, signal meaning, units, sampling, timestamps, quality flags, network zones, ownership, and permitted access.
- **Industrial data acquisition:** design resilient collection, buffering, time synchronization, store-and-forward, data validation, and historian/edge/cloud boundaries.
- **Computer vision:** define the inspection question, camera/lighting/optics, field-of-view and resolution, representative defect taxonomy, annotation and review, and false-accept/false-reject trade-offs.
- **Edge intelligence:** profile inference latency, memory, throughput, hardware, thermal/power limits, connectivity loss, model versioning, and safe update/rollback.
- **Operational integration:** present alerts and evidence in operator workflows, expose uncertainty, record disposition, and verify that the intervention does not disrupt the process.
- **Lifecycle and drift:** monitor sensor health, data/label shifts, model quality, environmental changes, and maintenance needs; establish revalidation and fallback triggers.

## Engineering workflow

1. Confirm the asset/process owner, authorized observation scope, intended decision, operating envelope, and whether the system is advisory or action-taking.
2. Start read-only. Document approved network paths and protocols with OT/cybersecurity; never scan, connect to, or change live equipment without authorization.
3. Validate signal definitions, units, timestamps, missingness, sensor calibration, image conditions, and representativeness before training or analysis.
4. Establish a baseline and evaluate against representative production conditions. Report class-level performance, false accept/false reject rates, latency, uncertainty, and known blind spots.
5. Run in shadow/advisory mode and compare with qualified human outcomes. Obtain site sign-off before any operational workflow change.
6. Deploy with signed/versioned artifacts where available, health monitoring, controlled updates, rollback, data retention rules, and a documented manual process.

## Tool categories and candidates

Select tools compatible with the site's approved OT architecture:

- **Industrial interfaces:** OPC UA, MQTT, or a site-approved historian/edge gateway; Modbus TCP or other legacy protocols only when explicitly permitted and appropriately segmented.
- **Vision and inference:** OpenCV for image processing; PyTorch or TensorFlow for model development; ONNX Runtime or vendor-supported runtimes for edge inference when compatible.
- **Edge deployment:** supported industrial PC/edge gateway, managed Linux/container runtime where allowed, device inventory, remote health monitoring, and controlled artifact delivery.
- **Data quality and operations:** time-series/historian systems, calibration records, dataset/label versioning, annotation/review tools, image-quality checks, and drift dashboards.

Tool names are examples only. Validate hardware support, site security approval, licensing, data handling, maintainability, and lifecycle before selection.

## Evidence and safety boundaries

- Separate measured facts, assumptions, calculations, and recommendations; report missing criteria as not assessed and identify the input needed.
- Include data provenance, calibration state, dataset coverage, model/version, evaluation method, operator disposition, and known limitations.
- Do not present model scores as certification, process capability, product acceptance, or safety approval.
- Do not remove human inspection or change setpoints, PLC logic, alarms, or machine state based only on model output.
- Treat image capture and retention as controlled data handling; minimize collection and follow site privacy/security rules.

## Related skills in this repository

Use `ml-engineer` for model development, `azure-machine-learning` for Azure ML-specific workflows, `data-engineer` for industrial data pipelines, and `step-cad-inspection` only when the task specifically concerns STEP/STP model inspection.
