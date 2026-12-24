# Copyright (c) 2024, RTE (https://www.rte-france.com)
#
# See AUTHORS.txt
#
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
#
# SPDX-License-Identifier: MPL-2.0
#
# This file is part of the GEMS Ecosystem project.
"""Consistency of the YAML artifacts

The libraries, catalogs, taxonomies and view configs of the package, wherever they
are stored: they are found by their root key (see `tests/consistency/yaml_artifacts.py`).
No Antares binary is needed: CI runs these tests first, in the "Consistency checks"
step, so they fail fast.
"""
