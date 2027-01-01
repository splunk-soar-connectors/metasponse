# This source file is metasponse_get_job_status.py.
#
# Copyright (c) 2023-2026 Splunk Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software distributed under
# the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
# either express or implied. See the License for the specific language governing permissions
# and limitations under the License.

import phantom.app as phantom

import metasponse_consts as consts
from actions import BaseAction


class JobStatus(BaseAction):
    """Class to handle get job status action."""

    def execute(self):
        """Execute get job status action."""

        ret_val, job_name = self._connector.util.validate_path_segment(
            self._action_result, self._param["job_name"], "job_name"
        )
        if phantom.is_fail(ret_val):
            return self._action_result.get_status()

        params = {"allow_stale": True}

        endpoint = consts.METASPONSE_PICK_UP_JOB_GET_JOB_STATUS.format(job_name=job_name)

        ret_val, response = self._connector.util.make_rest_call(
            endpoint, self._action_result, params=params, headers={}
        )
        if phantom.is_fail(ret_val):
            return self._action_result.set_status(
                phantom.APP_ERROR, consts.METASPONSE_JOB_STATUS_ERROR_MESSAGE
            )

        self._action_result.add_data(response)
        return self._action_result.set_status(
            phantom.APP_SUCCESS, consts.METASPONSE_JOB_STATUS_MESSAGE
        )
