# -*- coding: utf-8 -*-
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2021-present Kaleidos INC

import logging
from collections import Counter

logger = logging.getLogger(__name__)


def count_by_url(webhooks_args):
    """How many deliveries each webhook URL is about to receive."""
    counts = Counter(args[1] for args in webhooks_args)
    for url, count in counts.items():
        if count > 1:
            logger.warning("%d webhooks deliver to %s", count, url)
    return counts
