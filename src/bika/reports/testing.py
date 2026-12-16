# -*- coding: utf-8 -*-
from senaite.core.tests.layers import BASE_LAYER_FIXTURE
from plone.app.robotframework.testing import REMOTE_LIBRARY_BUNDLE_FIXTURE
from plone.app.testing import (
    applyProfile,
    FunctionalTesting,
    IntegrationTesting,
    PloneSandboxLayer,
)
from plone.testing import z2

import bika.reports
import transaction


class BikaReportsLayer(PloneSandboxLayer):

    defaultBases = (BASE_LAYER_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        # Load any other ZCML that is required for your tests.
        # The z3c.autoinclude feature is disabled in the Plone fixture base
        # layer.
        self.loadZCML(package=bika.reports)
        z2.installProduct(app, "bika.reports")

    def setUpPloneSite(self, portal):
        applyProfile(portal, 'bika.reports:default')
        transaction.commit()


BIKA_REPORTS_FIXTURE = BikaReportsLayer()


BIKA_REPORTS_INTEGRATION_TESTING = IntegrationTesting(
    bases=(BIKA_REPORTS_FIXTURE,),
    name='BikaReportsLayer:IntegrationTesting',
)


BIKA_REPORTS_FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(BIKA_REPORTS_FIXTURE,),
    name='BikaReportsLayer:FunctionalTesting',
)


BIKA_REPORTS_ACCEPTANCE_TESTING = FunctionalTesting(
    bases=(
        BIKA_REPORTS_FIXTURE,
        REMOTE_LIBRARY_BUNDLE_FIXTURE,
        z2.ZSERVER_FIXTURE,
    ),
    name='BikaReportsLayer:AcceptanceTesting',
)
