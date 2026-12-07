---
name: industrial-intelligence-vision-engineering
description: Engineer industrial intelligence, IIoT connectivity, industrial data acquisition, computer vision, and edge AI. Use for machine/line telemetry, OT-to-IT data flows, edge inference, visual inspection, condition monitoring, or industrial AI pilots; keep site authorization and operational safety central.
---

# Industrial Intelligence & Vision Engineering

Turn authorized industrial signals and images into reliable, maintainable decision support. Work with the site/process owner and OT, cybersecurity, controls, and safety specialists. Preserve the separation between analysis and machine control: do not make or recommend production writes without explicit site authorization and a reviewed safety design.

## Core capabilities

- **Industrial control and connectivity:** understand PLC I/O, scan cycles, tags, alarms, interlocks, states, HMI/SCADA/historian/robot/CNC interfaces, OPC UA, Modbus TCP, EtherNet/IP, PROFINET, MQTT, vendor protocols, network segmentation, timing, and signal consistency.
- **OT discovery:** map assets, signal names and meaning, units, sampling, timestamps, quality flags, machine states, network zones, owners, permitted access, and approved read/write boundaries.
- **Industrial data acquisition:** build resilient collection, buffering, time synchronization, store-and-forward, validation, historian/edge/cloud handoffs, and traceable commissioning records.
- **Sensors and process intelligence:** characterize force, vibration, acoustic, temperature, pressure, current, displacement, and other sensors; manage calibration, resolution, noise, filtering, mounting, feature extraction, frequency analysis, and process signatures.
- **Computer vision:** select cameras, lenses, lighting, optics, enclosures, triggering, FOV, depth, exposure, frame rate, calibration, preprocessing, detection/classification/segmentation/OCR/anomaly models, and representative defect data.
- **Vision validation:** measure precision/recall and false accept/reject by defect class and across shifts, products, machines, lighting, and operating conditions.
- **Edge intelligence:** profile latency, memory, throughput, hardware, thermal/power limits, bandwidth loss, model/configuration version, controlled updates, and rollback.
- **Industrial reliability and safety:** separate monitoring/advice from machine control, preserve safety interlocks, formal-change-control PLC/robot/parameter changes, coordinate OT cybersecurity/EHS/controls/maintenance, and maintain fail-safe recovery.

## Required knowledge

- PLC, robot, CNC, SCADA, HMI, historian, industrial PC, and control-system architectures.
- Industrial protocols, network zoning, segmentation/conduit, cybersecurity, and controlled remote access.
- IIoT architecture, edge computing, store-and-forward, telemetry, and time-series interpretation.
- Sensors, instrumentation, calibration, signal integrity, mounting, environmental limits, and noise.
- Machine vision optics, illumination, imaging, distortion, calibration, inspection, and OCR.
- Computer vision and edge-AI lifecycle, dataset/label quality, model drift, and retraining.
- Manufacturing processes, assembly, forming, welding, inspection, traceability, and product variation.
- Process variation versus sensor/acquisition faults.
- Machine risk assessment and the distinction between safety functions and advisory information.

## Tool and technology literacy

Use only site-approved tools and protocols:

- PLC/robot engineering environments, historian, OPC UA, MQTT, approved industrial gateways and PCs.
- Protocol diagnostic tools and network capture/diagnostic tools.
- Python/C/C++, OpenCV, approved vision SDK/frameworks, and edge inference runtimes.
- PyTorch/TensorFlow/ONNX or equivalent where compatible with site support and hardware.
- NVIDIA Jetson or industrial GPU/edge platforms where justified.
- Signal-processing/analytics libraries, oscilloscopes, DAQ devices, and calibration equipment.
- Version-controlled edge/PLC configurations, dataset/label/version records, commissioning and calibration files.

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
- Never scan or connect to live equipment until the asset owner, OT/cybersecurity, and scope are authorized.

## Practical assessment

Design a PLC/edge acquisition path and camera-based inspection solution. Demonstrate:

- Asset/scope authorization, read-only discovery, network zoning, signal semantics, timestamps, and quality flags.
- Camera/lighting, calibration, representative production data, dataset gaps, and defect taxonomy.
- False-accept/false-reject limits supplied by the process owner and class-level test results.
- Edge resource, latency, connectivity-loss, update, rollback, and manual-fallback behavior.
- Operator disposition, audit evidence, commissioning, drift triggers, and formal change control.
- A clear statement that the solution does not autonomously modify a safety or machine-control function.

## Key deliverables

- Industrial connectivity and signal-mapping standards.
- Validated machine/PLC/robot data-acquisition services.
- Edge gateway reference designs and deployment packages.
- Sensor integration and process-signature libraries.
- Vision/OCR solutions and evaluation datasets.
- Edge model deployment, monitoring, update, rollback, and revalidation procedures.
- Machine-state/production-event data contracts.
- OT integration, safety, commissioning, calibration, and as-built documentation.

## Measures of excellence

- Validated data availability and signal quality.
- Edge availability and recovery time.
- Inspection precision/recall and false acceptance/rejection rates.
- Detection latency and manual-inspection reduction.
- Verified defect reduction and production escapes.
- Reuse across assets/products and commissioning/change-control compliance.
- Stability across variants, shifts, lighting, sensors, maintenance, and environmental conditions.

## Related skills in this repository

Use `ml-engineer` for model development, `azure-machine-learning` for Azure ML-specific workflows, `data-engineer` for industrial data pipelines, and `step-cad-inspection` only when the task specifically concerns STEP/STP model inspection.
