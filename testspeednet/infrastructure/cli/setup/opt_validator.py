# -*- coding: UTF-8 -*-

'''
Module
    opt_validator.py
Copyright
    Copyright (C) 2016 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    testspeednet is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    testspeednet is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Validator for the CLI bundle options.
'''

from __future__ import annotations

from collections.abc import Mapping
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none

from testspeednet.infrastructure.cli.setup.keys import CLIBundleKeys
from testspeednet.infrastructure.cli.setup.options import CLIBundleOptions

__author__: str = 'Vladimir Roncevic'
__copyright__: str = '(C) 2027, https://vroncevic.github.io/testspeednet'
__credits__: list[str] = ['Vladimir Roncevic', 'Python Software Foundation']
__license__: str = 'https://github.com/vroncevic/testspeednet/blob/dev/LICENSE'
__version__: str = '2.0.1'
__maintainer__: str = 'Vladimir Roncevic'
__email__: str = 'elektron.ronca@gmail.com'
__status__: str = 'Updated'


class CLIBundleOptionsValidator:
    '''
        Validator for the CLI bundle options.

        It defines:

            :methods:
                | validate - Validates the CLI bundle options.
                | is_valid - Checks if the CLI bundle options is valid.
    '''

    @classmethod
    def validate(cls, options: CLIBundleOptions) -> None:
        '''
            Validates the CLI bundle options.

            :param options: The CLI bundle options to be validated.
            :exceptions:
                | ATSValueError: The CLI bundle options must be provided and have proper values.
                | ATSTypeError: The CLI bundle options must be an instance of Mapping and its
                | attributes must be instances of their respective types.
        '''
        ctx: str = 'cli_bundle_options_validator::validate(...)'
        msg_options_none: str = 'the cli bundle options must be provided'
        msg_options_istype: str = 'the cli bundle options must be a Mapping'

        not_none(options, ctx, msg_options_none)
        istype(options, Mapping, ctx, msg_options_istype)

        for attr_name, expected_type in CLIBundleKeys.get_option_to_type().items():
            msg_attr_name_none: str = f'the {attr_name.replace("_", " ")} must be provided'
            msg_attr_name_istype: str = f'the {attr_name.replace("_", " ")} must be an instance of {expected_type.__name__}'

            attribute = options.get(attr_name)

            not_none(attribute, ctx, msg_attr_name_none)
            istype(attribute, expected_type, ctx, msg_attr_name_istype)

    @classmethod
    def is_valid(cls, options: CLIBundleOptions) -> bool:
        '''
            Checks if the CLI bundle options is valid.

            :param options: The CLI bundle options to be checked.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(options)
            return True

        except (ATSValueError, ATSTypeError):
            return False
