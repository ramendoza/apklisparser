import pytest
from pathlib import Path

import logging

logger = logging.getLogger(__name__)

from apklisparser.apk import APK

apks = Path(__file__).parent.glob('*.apk')


@pytest.mark.parametrize('apk_file', apks)
def test_apk(apk_file):
    apk = APK(apk_file)
    apk.extract_icon(apk_file.with_suffix('.png'))
    logger.info("App: %s", apk.get_app_name())
    logger.info("Version code: %s", apk.get_androidversion_code())
    logger.info("Package: %s", apk.get_package())
    logger.info("Min SDK: %s", apk.get_min_sdk_version())
    logger.info("Target SDK: %s", apk.get_target_sdk_version())
    logger.info("Version name: %s", apk.get_androidversion_name())
    logger.info("Permissions: %s", apk.get_permissions())
