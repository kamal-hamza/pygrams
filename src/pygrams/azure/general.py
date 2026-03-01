import os
from pygrams.core.node import Node

class CostManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'cost-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Gear(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'gear.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Resourcegroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'resourcegroups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Versions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'versions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Developertools(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'developertools.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GlobeError(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'globe-error.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Subscriptions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'subscriptions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MediaFile(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'media-file.png'))
        super().__init__(id, width, height, icon_path, diagram)

class QuickstartCenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'quickstart-center.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceExplorer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'resource-explorer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostAnalysis(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'cost-analysis.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Support(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'support.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Troubleshoot(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'troubleshoot.png'))
        super().__init__(id, width, height, icon_path, diagram)

class HelpAndSupport(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'help-and-support.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Twousericon(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'twousericon.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Code(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'code.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceGroupList(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'resource-group-list.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Dashboard(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'dashboard.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Powershell(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'powershell.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlobBlock(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'blob-block.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ProductionReadyDatabase(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'production-ready-database.png'))
        super().__init__(id, width, height, icon_path, diagram)

class DevConsole(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'dev-console.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FolderWebsite(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'folder-website.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BizTalk(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'biz-talk.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Download(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'download.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Templates(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'templates.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WebSlots(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'web-slots.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Azurehome(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'azurehome.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FolderBlank(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'folder-blank.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WebsiteStaging(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'website-staging.png'))
        super().__init__(id, width, height, icon_path, diagram)

class RegionManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'region-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cubes(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'cubes.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageContainer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'storage-container.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Userprivacy(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'userprivacy.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FreeServices(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'free-services.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LogStreaming(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'log-streaming.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageQueue(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'storage-queue.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceLinked(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'resource-linked.png'))
        super().__init__(id, width, height, icon_path, diagram)

class TfsVcRepository(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'tfs-vc-repository.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Guide(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'guide.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Userhealthicon(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'userhealthicon.png'))
        super().__init__(id, width, height, icon_path, diagram)

class InputOutput(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'input-output.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Recent(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'recent.png'))
        super().__init__(id, width, height, icon_path, diagram)

class StorageAzureFiles(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'storage-azure-files.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Files(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'files.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Whatsnew(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'whatsnew.png'))
        super().__init__(id, width, height, icon_path, diagram)

class File(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'file.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Cache(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'cache.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Power(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'power.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WebTest(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'web-test.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tag(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'tag.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ssd(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'ssd.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ProcessExplorer(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'process-explorer.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Supportrequests(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'supportrequests.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Counter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'counter.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ResourceGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'resource-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Commit(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'commit.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MobileEngagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'mobile-engagement.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PowerUp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'power-up.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GlobeWarning(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'globe-warning.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Backlog(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'backlog.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Toolbox(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'toolbox.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Userresource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'userresource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class BlobPage(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'blob-page.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Information(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'information.png'))
        super().__init__(id, width, height, icon_path, diagram)

class MarketplaceManagement(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'marketplace-management.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Allresources(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'allresources.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Servicehealth(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'servicehealth.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Search(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'search.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagementPortal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'management-portal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Heart(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'heart.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Quickstartcenter(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'quickstartcenter.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServiceHealth(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'service-health.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Branch(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'branch.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Usericon(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'usericon.png'))
        super().__init__(id, width, height, icon_path, diagram)

class SearchGrid(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'search-grid.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LoadTest(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'load-test.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Module(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'module.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Error(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'error.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostManagementAndBilling(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'cost-management-and-billing.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Scheduler(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'scheduler.png'))
        super().__init__(id, width, height, icon_path, diagram)

class LaunchPortal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'launch-portal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ServerFarm(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'server-farm.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Tags(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'tags.png'))
        super().__init__(id, width, height, icon_path, diagram)

class PreviewFeatures(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'preview-features.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Mobile(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'mobile.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Learn(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'learn.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Location(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'location.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Marketplace(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'marketplace.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Managementgroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'managementgroups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Shareddashboard(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'shareddashboard.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Controls(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'controls.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Workbooks(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'workbooks.png'))
        super().__init__(id, width, height, icon_path, diagram)

class AllResources(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'all-resources.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ControlsHorizontal(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'controls-horizontal.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Bug(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'bug.png'))
        super().__init__(id, width, height, icon_path, diagram)

class ManagementGroups(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'management-groups.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Ftp(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'ftp.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Browser(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'browser.png'))
        super().__init__(id, width, height, icon_path, diagram)

class WebsitePower(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'website-power.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Reservations(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'reservations.png'))
        super().__init__(id, width, height, icon_path, diagram)

class GlobeSuccess(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'globe-success.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Media(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'media.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Workflow(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'workflow.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Builds(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'builds.png'))
        super().__init__(id, width, height, icon_path, diagram)

class FeaturePreviews(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'feature-previews.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Resource(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'resource.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Table(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'table.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostAlerts(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'cost-alerts.png'))
        super().__init__(id, width, height, icon_path, diagram)

class CostBudgets(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'cost-budgets.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Helpsupport(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'helpsupport.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Extensions(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'extensions.png'))
        super().__init__(id, width, height, icon_path, diagram)

class JourneyHub(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'journey-hub.png'))
        super().__init__(id, width, height, icon_path, diagram)

class Image(Node):
    def __init__(self, id: str, width: float = 60, height: float = 60, diagram=None) -> None:
        icon_path = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'resources', 'azure', 'general', 'image.png'))
        super().__init__(id, width, height, icon_path, diagram)

