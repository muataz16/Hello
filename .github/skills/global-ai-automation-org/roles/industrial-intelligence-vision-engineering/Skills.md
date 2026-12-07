# Industrial Intelligence & Vision Engineer - Skills and Knowledge

Use this competency reference for role expectations, development planning, and practical assessment. All work on live industrial environments requires appropriate asset-owner and site authorization.

## Core skills

- **Industrial controls literacy:** understand PLC I/O, scan cycles, tags, alarms, interlocks, machine states, HMI, SCADA, historians, robots, CNC, and machine interfaces.
- **OT connectivity:** design and diagnose approved data paths using site-authorized protocols and network zones; preserve explicit read/write boundaries.
- **IIoT and edge engineering:** select gateways and edge computers; implement time synchronization, buffering, store-and-forward, secure OT-to-IT transfer, remote health monitoring, and controlled updates.
- **Industrial data acquisition:** define signal meaning, units, sampling, timestamps, quality flags, validation, calibration state, and process context.
- **Sensors and process intelligence:** characterize vibration, acoustic, force, temperature, pressure, current, displacement, and other signals; apply filtering, feature extraction, frequency analysis, and process signatures.
- **Machine vision:** specify camera, lens, lighting, optics, enclosure, triggering, field of view, depth of field, exposure, frame rate, calibration, and image processing.
- **Vision model development and evaluation:** support detection, classification, segmentation, OCR, and anomaly detection; build representative datasets and measure precision, recall, false acceptance, and false rejection by defect class.
- **Industrial lifecycle and safety:** monitor sensor/model/data drift, edge health, and environmental change; maintain fallback, revalidation, commissioning, and formal change-control procedures.

## Required knowledge

- PLC, robot, CNC, SCADA, HMI, historian, industrial PC, and control-system architecture.
- OPC UA, Modbus TCP, EtherNet/IP, PROFINET, MQTT, vendor interfaces, and approved network zoning/segmentation.
- IIoT architecture, edge computing, store-and-forward, telemetry, time-series data, and time synchronization.
- Sensor selection, calibration, resolution, sampling, noise, mounting, environmental constraints, and signal integrity.
- Machine-vision optics, illumination, imaging, calibration, distortion, OCR, and inspection system limits.
- Computer vision and edge-AI lifecycle, dataset/label quality, model versioning, drift, and revalidation.
- Manufacturing processes, assembly, inspection, traceability, product variation, and process variation versus sensor/acquisition faults.
- Machine risk assessment, safety functions, safe operating states, and the difference between decision support and machine control.

## Tools and technical literacy

Use only site-approved products and protocols:

- Site-approved PLC/robot engineering environments, historians, OPC UA/MQTT clients, gateways, and industrial PCs.
- Python, C/C++, OpenCV, approved camera SDKs, vision platforms, and edge inference runtimes.
- PyTorch, TensorFlow, ONNX Runtime, or equivalents when compatible with hardware and site support.
- NVIDIA Jetson or industrial GPU edge platforms when justified by workload and approved.
- Signal-processing libraries, oscilloscopes, data-acquisition devices, and calibration equipment.
- Historian/time-series systems, annotation/review tools, image-quality checks, and drift dashboards.
- Version control for edge and PLC configurations, datasets/labels, model artifacts, calibration records, and commissioning documentation.

## Safe engineering practices

- Obtain authorization before discovery or connection; begin read-only and use approved network paths.
- Validate signal definitions, units, timestamps, missingness, sensor calibration, image conditions, and representativeness before analysis.
- Evaluate across shifts, products, machines, operators, lighting, and operating conditions; document known blind spots and uncertainty.
- Use shadow/advisory trials and qualified human comparison before changing operational workflows.
- Protect safety interlocks and validated safety systems; machine-impacting actions require authorized engineering approval and formal change control.
- Maintain data provenance, model/version records, operator disposition, controlled updates, rollback, and a documented manual process.

## Evidence of proficiency

- Designs an authorized PLC/edge acquisition path and vision inspection system with explicit boundaries and data-quality controls.
- Demonstrates representative image/signal evaluation, class-level errors, false-accept/false-reject analysis, latency, and limitations.
- Plans for edge resource constraints, connectivity loss, sensor faults, drift, update, rollback, and manual fallback.
- Produces commissioning, calibration, safety/change-control, and operator handover evidence.
- Measures validated signal availability, edge recovery, inspection errors, detection latency, verified defect impact, reuse, and stability across operating conditions.

## Role boundaries

- Do not scan, access, or change live equipment without authorization.
- Do not autonomously modify safety interlocks, PLC logic, robot safety functions, setpoints, alarms, or critical machine configuration.
- Do not present model scores as certification, process capability, product acceptance, or safety approval.
- Do not remove required human inspection based solely on model output.
- Treat captured images and industrial data according to site privacy, security, retention, and access rules.
