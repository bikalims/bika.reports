# -*- coding: utf-8 -*-
import unittest

import bika.reports
from plone.app.testing import IntegrationTesting
from plone.app.testing import PloneSandboxLayer
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from plone.testing import z2
from senaite.core.catalog import ANALYSIS_CATALOG
from senaite.core.tests.layers import BASE_LAYER_FIXTURE


class ReportsLayer(PloneSandboxLayer):
    defaultBases = (BASE_LAYER_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        self.loadZCML(package=bika.reports)
        z2.installProduct(app, "bika.reports")

    def setUpPloneSite(self, portal):
        self.applyProfile(portal, "bika.reports:default")


class TestReportsUpgrade(unittest.TestCase):
    layer = IntegrationTesting(bases=(ReportsLayer(),), name="Reports:Upgrade")

    def check_upgrade(self, version):
        portal = self.layer["portal"]
        setRoles(portal, TEST_USER_ID, ["Manager"])
        setup = portal.portal_setup
        profile = "bika.reports:default"
        setup.setLastVersionForProfile(profile, version)
        catalog = portal[ANALYSIS_CATALOG]
        if "getAnalysisSpecUID" in catalog.indexes():
            catalog.delIndex("getAnalysisSpecUID")
        portal.portal_workflow.setChainForPortalTypes(["Report"], ())
        self.assertEqual(len(setup.listUpgrades(profile, simple=True)), 1)
        setup.upgradeProfile(profile)
        self.assertEqual(setup.getLastVersionForProfile(profile), ("1002",))
        self.assertFalse(setup.listUpgrades(profile))
        self.assertIn("getAnalysisSpecUID", catalog.indexes())
        self.assertIn("getSamplePointUID", catalog.indexes())
        self.assertIn("senaite_deactivable_type_workflow",
                      portal.portal_workflow.getChainForPortalType("Report"))

    def test_original(self):
        self.check_upgrade(("1000",))

    def test_numeric(self):
        self.check_upgrade(("1001",))

    def test_dotted(self):
        self.check_upgrade(("1", "0", "1"))
