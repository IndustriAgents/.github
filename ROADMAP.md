# Roadmap and research

We organize work around three questions. Priorities can change as we learn from users and contributors.

| Area | Available today | Next research question |
| --- | --- | --- |
| Connect | [Protocol adapters and simulators](https://github.com/IndustriAgents/IndustriConnect#projects-overview) | Which operations behave consistently across simulators and physical equipment? |
| Context | [OntoLab](https://github.com/IndustriAgents/OntoLab) extracts facts with source passages. | How reliably can a reviewer trace a machine signal to the right passage across manual revisions? |
| Control | [Server permissions](https://industriagents.com/control) restrict writes. | Can a shared policy and approval workflow give consistent decisions across adapters? |

## Reproduce a result

- [Run the offline station benchmark](https://github.com/IndustriAgents/IndustriConnect/tree/main/examples). Check 24 combinations of signal evidence and simulated permissions with Python.

- Read the [IndustriConnect paper](https://arxiv.org/abs/2603.24703) and explore the [suite](https://github.com/IndustriAgents/IndustriConnect).
- Try the [OPC UA simulated plant](https://github.com/IndustriAgents/OPCUA-MCP#try-it-without-hardware) and examine the [runtime comparison](https://github.com/IndustriAgents/OPCUA-MCP/blob/main/docs/compatibility.md).
- Explore [OntoLab evaluation materials](https://github.com/IndustriAgents/OntoLab/tree/main/eval).

For a reproducibility report, include the project revision, environment, input fixture, expected result and observed outcome. Use synthetic data or examples you can share publicly. [Contributing guide](CONTRIBUTING.md)
