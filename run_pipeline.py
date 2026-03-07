"""
This is the Top-level entrypoint for the Formula1 Batch Processing Data Pipeline.
This file simply calls the orchestrator.
"""

from pipeline.orchestration.orchestrator import main

if __name__ == "__main__":
    main()