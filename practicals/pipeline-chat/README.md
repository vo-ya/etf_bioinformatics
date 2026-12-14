# From FASTQ to a chatbot that reruns the analysis

Upload [exercise.ipynb](exercise.ipynb) or [solutions.ipynb](solutions.ipynb) through **File → Upload notebook** in [Colab](https://colab.research.google.com/). Each edition stands alone. The instructor edition includes worked answers. Keep one runtime throughout. Reserve 90 teaching minutes and leave the remaining 30 minutes of the two-hour session open.

| Minutes | Student activity | What to check |
|---|---|---|
| 0–10 | Install tools, generate the fictional sample and inspect FASTQ | Students distinguish preview size from record count. |
| 10–20 | Align reads with BWA-MEM and compare two SAM records | Ask how 100M can include a mismatch. |
| 20–30 | Sort and index BAM, then query two sites | Ask why a mapped read need not cover both sites. |
| 30–45 | Call a variant with BCFtools and check the genotype | Compare the allele depths with the two constructed copies. |
| 45–55 | Load Qwen and predict tool choices | Compare paraphrases before granting execution permission. |
| 55–70 | Read the registered scripts, inspect the tool functions and test rejection | Only the notebook author supplies Bash. |
| 70–82 | Ask for a new run and compare outputs | Check distinct paths, logs, VCF fields and report. |
| 82–90 | Audit the generated explanation | Ask students to cite the VCF fields supporting their correction. |

## Instructor preparation

Try a fresh runtime before class. Allow for network delays when installing BWA, SAMtools, BCFtools and Transformers and downloading approximately 1 GB of model weights. GPU is optional. A CPU runtime can run the same notebook. The reference and reads are generated locally. All reads overlap one site by design. This small fixture tests file handling and reproducibility. It cannot estimate caller accuracy on real sequencing data.

If the model selects the wrong tool, record the mismatch as a teaching example. Use `/run` with the run switch enabled, then `/status` and `/report`. These shortcuts still execute the real tools. If model download is unavailable, the registration, tools, chat and comparison cells work with slash commands alone after Part 1. Resume inference once the model is available.

Collect a saved notebook with explanations and both run paths, plus the generated Markdown report. Files in runtime storage disappear after the runtime is discarded.

## Maintenance

Edit [build_notebook.py](build_notebook.py) and run `python3 practicals/pipeline-chat/build_notebook.py` from the repository root. Both editions share executable cells. Tool manuals and the pinned model's source are linked inside the notebook.
