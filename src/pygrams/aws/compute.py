import os
from pygrams.core.node import Node

class Batch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'batch.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticKubernetesService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-kubernetes-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2Ami(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-ami.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Compute(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'compute.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticBeanstalkRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-beanstalk-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxFrost(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-frost.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2ContainerRegistryRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-container-registry-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2ImageBuilder(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-image-builder.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2Rescue(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-rescue.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxDeadlineRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-deadline-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticContainerServiceContainer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-container-service-container.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2SpotInstance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-spot-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxStokeRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-stoke-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ComputeRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'compute-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ComputeOptimizer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'compute-optimizer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxStoke(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-stoke.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticContainerServiceServiceConnect(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-container-service-service-connect.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2Instance(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-instance.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2Rounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxDraftRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-draft-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticContainerServiceService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-container-service-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2ContainerRegistry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-container-registry.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BatchRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'batch-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticContainerServiceTask(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-container-service-task.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxDeadline(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-deadline.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Fargate(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'fargate.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxKrakatoaRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-krakatoa-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Wavelength(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'wavelength.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Outposts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'outposts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationAutoScalingRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'application-auto-scaling-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2Instances(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-instances.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticContainerServiceRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-container-service-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticKubernetesServiceRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-kubernetes-service-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppRunner(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'app-runner.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LambdaRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'lambda-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticBeanstalkDeployment(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-beanstalk-deployment.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxDraft(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-draft.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxFrostRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-frost-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2ContainerRegistryImage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-container-registry-image.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FargateRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'fargate-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmwareCloudOnAws(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'vmware-cloud-on-aws.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxXmeshRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-xmesh-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LambdaFunction(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'lambda-function.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxXmesh(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-xmesh.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2AutoScaling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-auto-scaling.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Lambda(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'lambda.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LocalZones(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'local-zones.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmwareCloudOnAwsRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'vmware-cloud-on-aws-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OutpostsRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'outposts-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticBeanstalkApplication(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-beanstalk-application.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxKrakatoa(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-krakatoa.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxSequoiaRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-sequoia-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticContainerService(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-container-service.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LightsailRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'lightsail-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationAutoScaling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'application-auto-scaling.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2ElasticIpAddress(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-elastic-ip-address.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServerlessApplicationRepositoryRounded(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'serverless-application-repository-rounded.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServerlessApplicationRepository(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'serverless-application-repository.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ElasticBeanstalk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'elastic-beanstalk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ThinkboxSequoia(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'thinkbox-sequoia.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Lightsail(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'lightsail.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ec2ContainerRegistryRegistry(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'aws', 'compute', 'ec2-container-registry-registry.png'))
        super().__init__(id, width, height, icon_path, diagram)

