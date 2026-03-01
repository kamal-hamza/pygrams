import os
from pygrams.core.node import Node

class SpringCloud(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'spring-cloud.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmWindows(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm-windows.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Workspaces(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'workspaces.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerServicesDeprecated(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'container-services-deprecated.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Vm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'container-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MeshApplications(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'mesh-applications.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BatchAccounts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'batch-accounts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudsimpleVirtualMachines(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'cloudsimple-virtual-machines.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DiskEncryptionSets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'disk-encryption-sets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Hosts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'hosts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ImageTemplates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'image-templates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DisksClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'disks-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmScaleSets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm-scale-sets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmImagesClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm-images-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SharedImageGalleries(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'shared-image-galleries.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DiskSnapshots(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'disk-snapshots.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualMachinesClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'virtual-machines-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CitrixVirtualDesktopsEssentials(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'citrix-virtual-desktops-essentials.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceFabricClusters(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'service-fabric-clusters.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MaintenanceConfiguration(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'maintenance-configuration.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RestorePoints(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'restore-points.png'))
        super().__init__(id, width, height, icon_path, diagram)

class KubernetesServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'kubernetes-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SapHanaOnAzure(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'sap-hana-on-azure.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ImageDefinitions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'image-definitions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureComputeGalleries(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'azure-compute-galleries.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AzureSpringApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'azure-spring-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmScaleSet(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm-scale-set.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FunctionApps(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'function-apps.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AppServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'app-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OsImagesClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'os-images-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class OsImages(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'os-images.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerInstances(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'container-instances.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ImageVersions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'image-versions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ContainerRegistries(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'container-registries.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudServicesClassic(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'cloud-services-classic.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MetricsAdvisor(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'metrics-advisor.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HostPools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'host-pools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ApplicationGroup(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'application-group.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Workspaces2(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'workspaces-2.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagedServiceFabric(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'managed-service-fabric.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AutomanagedVm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'automanaged-vm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Disks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'disks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DisksSnapshots(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'disks-snapshots.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RestorePointsCollections(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'restore-points-collections.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AvailabilitySets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'availability-sets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmImages(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm-images.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HostGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'host-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Images(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'images.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VmLinux(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'vm-linux.png'))
        super().__init__(id, width, height, icon_path, diagram)

class VirtualMachine(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'virtual-machine.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CloudServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'compute', 'cloud-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

