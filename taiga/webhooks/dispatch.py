# -*- coding: utf-8 -*-
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
#
# Copyright (c) 2021-present Kaleidos INC

from django.conf import settings

from taiga.projects.history.choices import HistoryType

from . import tasks


def choose_webhook_task(history_entry):
    """Return the webhook task for a history entry and the extra arguments it needs."""
    if history_entry.type == HistoryType.create:
        return tasks.create_webhook, []
    if history_entry.type == HistoryType.change:
        return tasks.change_webhook, [history_entry]
    if history_entry.type == HistoryType.delete:
        return tasks.delete_webhook, []
    raise ValueError("Unknown history entry type: {}".format(history_entry.type))


def execute_webhook_task(task, webhooks_args):
    """Run the task once per webhook, through Celery when it is enabled."""
    for webhook_args in webhooks_args:
        if settings.CELERY_ENABLED:
            task.delay(*webhook_args)
        else:
            task(*webhook_args)
