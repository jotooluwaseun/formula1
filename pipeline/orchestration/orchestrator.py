import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from pipeline.orchestration.utils.job_runner import JobRunner
from pipeline.src.paths import LOGS_PATH

from pipeline.orchestration.jobs.ingestion_jobs.circuits_ingestion_job import CircuitsIngestionJob
from pipeline.orchestration.jobs.ingestion_jobs.constructors_ingestion_job import ConstructorsIngestionJob

def run_job(job):
    runner = JobRunner(job)
    runner.run()
    return job.name

def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(str(LOGS_PATH / "pipeline.log")),
            logging.StreamHandler()
        ],
        force=True
    )

    logging.info("Starting Formula1 Orchestrator")

    jobs = [
        # Ingestion Jobs
        CircuitsIngestionJob(),
        ConstructorsIngestionJob()
    ]  # Add more jobs as needed
    
    # Run all jobs concurrently
    with ThreadPoolExecutor(max_workers=len(jobs)) as executor:
        futures = {executor.submit(run_job, job): job for job in jobs}

        for future in as_completed(futures):
            job_name = futures[future].name
            try:
                future.result()
                logging.info(f"{job_name} completed successfully")
            except Exception as e:
                logging.error(f"{job_name} failed: {e}")
                pass

if __name__ == "__main__":
    main()