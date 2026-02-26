import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions


def say_hello(name):
    print(f"hello {name} welcome to gcp!")
    return name


def run_pipeline():

    options = PipelineOptions(
        runner="DirectRunner",
        project="gcp-bq-dataflow-dev",
        region="asia-south1",
        temp_location="gs://my-fraud-bucket-2025/temp",
        job_name="hello-pipeline"
    )

    with beam.Pipeline(options=options) as p:
        (
            p | "create names" >> beam.Create(["Rajasekhar reddy","Murugan","sonu","vignu","vishu"])
            | "say hello" >>beam.Map(say_hello)

        )
if __name__ =="__main__":
    run_pipeline()






