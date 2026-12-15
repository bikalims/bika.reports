# -*- coding: utf-8 -*-
from bika.lims import api
from bika.reports import logger
from bika.reports import PROFILE_ID
from bika.reports import PROJECTNAME
from senaite.core.catalog import ANALYSIS_CATALOG
from senaite.core.catalog import REPORT_CATALOG
from senaite.core.upgrade import upgradestep


@upgradestep(PROJECTNAME, "1.0.2")
def upgrade(tool):
    """Repair either legacy path in the caller's upgrade transaction."""
    tool.runImportStepFromProfile(PROFILE_ID, "workflow",
                                  run_dependencies=False)
    workflow = api.get_tool("portal_workflow").getWorkflowById(
        "senaite_deactivable_type_workflow")
    reports = api.get_tool(REPORT_CATALOG)
    for brain in reports.unrestrictedSearchResults(portal_type="Report"):
        report = brain.getObject()
        if report is None:
            logger.warning("Missing report at %s", brain.getPath())
            continue
        workflow.updateRoleMappingsFor(report)
        report.reindexObject(idxs=["allowedRolesAndUsers"])

    # Both indexes can exist without values for historical analyses.
    catalog = api.get_tool(ANALYSIS_CATALOG)
    indexes = ["getSamplePointUID", "getAnalysisSpecUID"]
    for name in indexes:
        if name not in catalog.indexes():
            catalog.addIndex(name, "FieldIndex")
    catalog.manage_reindexIndex(indexes)
