from concurrent.futures import ThreadPoolExecutor, as_completed
from pipeline.orchestration.jobs.ingestion_job import IngestionJob
from pipeline.orchestration.utils.job_runner import JobRunner
import logging

def run_job(job):
    runner = JobRunner(job)
    runner.run()
    return job.name


def main():
    jobs = [IngestionJob()]
    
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