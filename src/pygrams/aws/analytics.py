import os
from pygrams.core.node import Node

class KinesisVideoStreams(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'kinesis-video-streams.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RedshiftDenseComputeNode(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'redshift-dense-compute-node.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Redshift(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'redshift.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Athena(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'athena.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EmrEngine(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'emr-engine.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataPipeline(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'data-pipeline.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GlueCrawlers(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'glue-crawlers.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EmrHdfsCluster(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'emr-hdfs-cluster.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticsearchService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'elasticsearch-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EmrEngineMaprM3(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'emr-engine-mapr-m3.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KinesisDataStreams(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'kinesis-data-streams.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KinesisDataFirehose(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'kinesis-data-firehose.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EmrCluster(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'emr-cluster.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EmrEngineMaprM7(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'emr-engine-mapr-m7.png'))
        super().__init__(id, width, height, icon_path, diagram)

class EmrEngineMaprM5(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'emr-engine-mapr-m5.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AmazonOpensearchService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'amazon-opensearch-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Emr(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'emr.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Quicksight(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'quicksight.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudsearchSearchDocuments(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'cloudsearch-search-documents.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Glue(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'glue.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KinesisDataAnalytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'kinesis-data-analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RedshiftDenseStorageNode(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'redshift-dense-storage-node.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DataLakeResource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'data-lake-resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedStreamingForKafka(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'managed-streaming-for-kafka.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GlueDataCatalog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'glue-data-catalog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Analytics(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'analytics.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Kinesis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'kinesis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LakeFormation(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'lake-formation.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cloudsearch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'analytics', 'cloudsearch.png'))
        super().__init__(id, width, height, icon_path, diagram)

