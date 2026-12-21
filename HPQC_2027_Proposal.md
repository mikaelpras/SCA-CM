# HPQC IP project proposal for 2027

**High-performance post-quantum cryptography IP**

Build a shared hardware accelerator for ML-DSA-87 and ML-KEM-1024. The goal is to beat Adams Bridge on all six operations at a common clock, first with the base design and then with countermeasures enabled.

## Decision requested

Approve the two parameter sets and release dates. Confirm parallel design and verification support, access to SRAM models and synthesis tools, and a security reviewer for the second phase.

## Release decisions

| Target date | Deliverable |
| --- | --- |
| 25 June 2027 | Hand off the base IP for internal integration once all six operations pass verification. Provide reproducible RTL, test results, timing and area reports, and an integration guide. |
| 24 December 2027 | Deliver the protected configuration, repeat the six benchmarks and document protection coverage, overhead, evaluation results and residual risks. |

The dates cover internal RTL handoff. Product certification and silicon qualification require separate plans.

## Development schedule

| Phase | Workstream | Start | Finish |
| --- | --- | --- | --- |
| 1. Base IP | Reference and exploration | 4 Jan | 12 Feb |
| 1. Base IP | Architecture and interfaces | 1 Feb | 26 Feb |
| 1. Base IP | RTL and integration | 15 Feb | 7 May |
| 1. Base IP | Verification and synthesis | 18 Jan | 11 Jun |
| 1. Base IP | Base IP handoff | 24 May | 25 Jun |
| 2. Protected IP | Protection scope and design | 7 Jun | 23 Jul |
| 2. Protected IP | Countermeasure implementation | 26 Jul | 24 Sep |
| 2. Protected IP | Evaluation and regression | 16 Aug | 10 Dec |
| 2. Protected IP | Fixes and retesting | 25 Oct | 26 Nov |
| 2. Protected IP | Protected IP handoff | 29 Nov | 24 Dec |

In June, the team defines protection requirements while the base RTL undergoes final checks.

## How management will track progress

- **Every 2 to 3 weeks** — Send a short update, then use the second report each month for a decision. Show results against plan, the largest risk, its owner and the next deliverable.
- **February review** — Validate the June date against the shared-engine model, available staff and timing targets. If integration work exceeds capacity, request support or revise the date.
- **Success measure** — A performance win requires fewer core cycles on each of the six matched operations. Report integration readiness and benchmark results separately.

## Phase 1. Base IP development

**January to June 2027**

Use the first two months to choose an architecture, then demonstrate all six operations by April. Reserve May and June for integration, optimization and release testing.

| Date | Format | Milestone | Lead | Evidence to present | Decision or next action |
| --- | --- | --- | --- | --- | --- |
| 15 Jan | Brief | **Scope and reference** | IP lead | Show the six operation definitions, FIPS test sources and Adams Bridge version. List missing tools or inputs. | Confirm the two parameter sets, reviewers and target process. |
| 29 Jan | Review | **Benchmark plan** | IP lead | Show one reproducible reference run per algorithm, the timing boundary and a plan to resolve any mismatch. | Approve workloads, clock and area budgets. Assign gaps by date. |
| 12 Feb | Brief | **Architecture options** | Architecture | Compare full-operation cycle estimates, peak SRAM use and stalls for the candidate designs. | Shortlist the design with the best latency within the memory budget. |
| 26 Feb | Review | **Architecture freeze** | Architecture | Present the block diagram, six cycle budgets, interfaces, memory map and verification plan. | Select the shared datapath. Reserve space and interfaces for protection. |
| 12 Mar | Brief | **Shared arithmetic** | RTL design | Show transform and multiply tests for both algorithms. Compare RTL cycles with model estimates. | Resolve arithmetic mismatches or bank conflicts before integration. |
| 26 Mar | Review | **Shared engine** | RTL design | Demonstrate hashing, sampling and memory traffic together. Show stalls, area and first timing results. | Approve integration or select a simpler schedule if timing slips. |
| 9 Apr | Brief | **ML-KEM flows** | RTL design | Demonstrate key generation, encapsulation and decapsulation. Report vector passes and rejection cases. | Assign remaining ML-KEM issues and confirm the ML-DSA test plan. |
| 23 Apr | Review | **ML-DSA flows** | RTL design | Demonstrate key generation, signing with retries and verification. Show cycle counts for all six operations. | Review the largest performance gap and agree on a fix for May. |
| 7 May | Brief | **IP integration** | Verification | Show host commands, back-to-back operations, reset, error handling and zeroization in simulation. | Resolve interface issues and confirm the integration test list. |
| 21 May | Review | **Release candidate** | IP lead | Report test counts, coverage gaps, open defects, timing and speed versus Adams Bridge by operation. | Freeze features. Assign each release blocker an owner and due date. |
| 11 Jun | Brief | **Release rehearsal** | IP lead | Show a clean rebuild, regression rerun, synthesis report and draft integration guide. List protection needs. | Confirm fixes for June and reserve security review capacity. |
| 25 Jun | Release | **Base IP handoff** | IP lead | Present the versioned RTL package, six comparisons, test logs, integration demo and unresolved risks. | Accept or hold the base release. Approve the protection scope for July. |

### Example of an early progress report

> The ML-DSA model schedules a forward or inverse transform in 164 cycles using eight single-port SRAM banks. We still need to measure full operations with hashing, sampling and memory stalls included. By 12 February, we will compare those estimates with the six Adams Bridge reference values.

*The December 2026 architecture study provides the model estimate. The first RTL comparison is due in March.*

## Phase 2. Countermeasures and protected IP

**June to December 2027**

Propose side-channel masking for sensitive arithmetic and SHAKE operations, with a dedicated randomness interface. In June, decide whether fault protection also belongs in scope.

| Date | Format | Milestone | Lead | Evidence to present | Decision or next action |
| --- | --- | --- | --- | --- | --- |
| 9 Jul | Brief | **Protection coverage** | Security | Map approved protections to operations and data paths. State key-use assumptions and exclusions. | Confirm which paths require protection and who reviews them. |
| 23 Jul | Review | **Protection design** | Security | Compare masking options, randomness demand, memory, expected cycle cost and the evaluation plan. | Approve the protection design, resource limits and acceptance tests. |
| 13 Aug | Brief | **Randomness interface** | RTL design | Show supply versus peak demand, interface tests, stall behavior and safe startup and reset. | Resolve any supply gap before integrating protected blocks. |
| 27 Aug | Review | **Protected blocks** | RTL design | Show block-level functional matches, estimated overhead and the results of the design review. | Decide whether to proceed with integration or revise the design. |
| 10 Sep | Brief | **Protected ML-KEM** | Verification | Show protected ML-KEM vector results, rejection behavior and latency relative to the June build. | Assign any remaining correctness or performance issues. |
| 24 Sep | Review | **Protected ML-DSA** | IP lead | Show protected signing and key generation, verification results, retry statistics and shared-core tests. | Accept the integrated build for evaluation or list required fixes. |
| 8 Oct | Brief | **Evaluation readiness** | Security | Report regression results for both modes, review coverage, evaluation platform and open dependencies. | Confirm evaluation access and resolve gaps in the agreed test scope. |
| 22 Oct | Review | **Security evaluation** | Security | Report completed checks, findings by severity, evidence limits and deviations from the agreed criteria. | Assign corrective actions and independent review dates. |
| 12 Nov | Brief | **Fixes and overhead** | RTL design | Show retest results and changes in cycles, frequency, area, memory and randomness versus June. | Choose optimizations that preserve the approved protection scope. |
| 26 Nov | Review | **Release candidate** | IP lead | Present the protected comparison, closure of critical findings, regression results and remaining risks. | Freeze RTL if readiness criteria hold. Schedule final retests. |
| 10 Dec | Brief | **Release rehearsal** | Verification | Show an independent rebuild, replay of benchmarks, protection configuration and remaining limitations. | Resolve documentation gaps and route exceptions for review. |
| 24 Dec | Release | **Protected IP handoff** | IP lead | Present the protected package, comparison by operation, evaluation report and residual risk register. | Accept or hold the release. Record any follow-up owner and due date. |

### What the protected release must document

For each agreed countermeasure, identify the covered blocks, assumptions, checks performed, results and remaining limitations. Report the cost in cycles, area, memory and random bits per operation against the June build. Keep independent review findings open until retesting confirms closure.

*If the evaluation platform is unavailable, state which checks remain pending. Limit release claims to the evidence reviewed and schedule the missing work.*

## Performance and acceptance

Compare each release with the matching Adams Bridge v3.0 configuration. For June, a 15% cycle reduction is a proposed stretch target. Any strictly lower count wins that operation under matched conditions.

### Core cycles per operation

| Parameter set | Operation | Adams Bridge base | HPQC June stretch limit | Adams Bridge protected |
| --- | --- | ---: | ---: | ---: |
| ML-DSA-87 | Key generation | 15,199 | 12,919 | 17,428 |
| ML-DSA-87 | Sign (4 rounds) | 115,093 | 97,829 | 126,937 |
| ML-DSA-87 | Verify | 18,252 | 15,514 | 18,252 |
| ML-KEM-1024 | Key generation | 6,685 | 5,682 | 7,441 |
| ML-KEM-1024 | Encapsulate | 7,975 | 6,778 | 8,815 |
| ML-KEM-1024 | Decapsulate | 11,144 | 9,472 | 11,986 |

Reference counts come from the Caliptra 2.1 performance tables. The June stretch column rounds 85% of each base reference down to whole cycles. HPQC measurements are pending.

### Benchmark rules

- **Match the workload** — Pin the reference revision, message length, inputs, mode and one-cycle SRAM. Count core busy cycles from assertion to deassertion. Report host transfers separately.
- **Measure signing** — Use a four-round signature for the published comparison. Also report the mean, 95th percentile, sample count and retry distribution on a shared workload.
- **Check real latency** — Report clock frequency, timing slack, area, SRAM and estimated power under common constraints. Divide cycles by MHz to obtain microseconds. Flag any missing timing evidence.
- **Match protections** — Compare like protection coverage and key-use assumptions. If scope differs, label the comparison as indicative and withhold a protected performance claim.

### Release criteria

- **Both releases** — Pass every agreed known-answer and negative test. Close critical defects, review coverage and timing exceptions, and reproduce the build and regression from the release tag.
- **Protected release** — Repeat functional tests in both modes. Meet the July evaluation criteria, close critical security findings, and obtain reviewer acceptance of any residual risks.
- **If a target slips** — Report partial wins by operation. Identify the gap, owner, corrective action and retest date. Request explicit approval before handing off IP with a performance gap.

### References

- CHIPS Alliance, Caliptra 2.1 — [ML-DSA-87 performance](https://chipsalliance.github.io/caliptra-web/docs/2.1/hardware/adams_bridge_mldsa.html) and [ML-KEM-1024 performance](https://chipsalliance.github.io/caliptra-web/docs/2.1/hardware/adams_bridge_mlkem.html)
- NIST — [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final), [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final), [NIST test vectors](https://github.com/usnistgov/ACVP-Server/tree/master/gen-val/json-files)

## Detailed work plan

Lead roles are proposed assignments. The schedule assumes that design and verification can proceed in parallel.

### Base IP development

| Work package | Proposed lead | Start | Finish |
| --- | --- | --- | --- |
| Reference and requirements | IP lead | 4 Jan | 29 Jan |
| Design exploration and modeling | Architecture | 18 Jan | 12 Feb |
| Architecture and interfaces | Architecture | 1 Feb | 26 Feb |
| Reference model and testbench | Verification | 18 Jan | 12 Mar |
| Shared arithmetic and memory RTL | RTL design | 15 Feb | 26 Mar |
| ML-KEM implementation | RTL design | 15 Mar | 9 Apr |
| ML-DSA implementation | RTL design | 22 Mar | 23 Apr |
| Host interface and integration | RTL design | 12 Apr | 7 May |
| Regression and coverage | Verification | 1 Mar | 11 Jun |
| Timing, area and performance | IP lead | 15 Mar | 11 Jun |
| Base IP release and handoff | IP lead | 24 May | 25 Jun |

### Countermeasures and protected IP

| Work package | Proposed lead | Start | Finish |
| --- | --- | --- | --- |
| Scope and protection requirements | Security | 7 Jun | 9 Jul |
| Countermeasure architecture | Security | 1 Jul | 23 Jul |
| Randomness and protected blocks | RTL design | 26 Jul | 27 Aug |
| Protected ML-KEM integration | RTL design | 23 Aug | 10 Sep |
| Protected ML-DSA integration | RTL design | 30 Aug | 24 Sep |
| Regression of both builds | Verification | 16 Aug | 10 Dec |
| Security evaluation and review | Security | 20 Sep | 22 Oct |
| Fixes, optimization and retest | IP lead | 25 Oct | 26 Nov |
| Protected IP release and handoff | IP lead | 29 Nov | 24 Dec |

## Progress report template

**Report date** [date]  
**Milestone** [name]  
**Status** [on track, at risk, blocked or complete]

| Report item | What to include | Update |
| --- | --- | --- |
| Progress | What changed since the previous report? Include the test log, design review or other evidence. |  |
| Results | How does the latest measurement compare with the target? Identify estimates and measured results separately. |  |
| Risk | What could delay the next milestone? Who will address it, and how? |  |
| Next deliverable | What will be ready for the next review, who owns it and when is it due? |  |
| Decision | What decision or support is needed, and by when? |  |
