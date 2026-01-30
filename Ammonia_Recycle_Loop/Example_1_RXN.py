#################################################################################
# The Institute for the Design of Advanced Energy Systems Integrated Platform
# Framework (IDAES IP) was produced under the DOE Institute for the
# Design of Advanced Energy Systems (IDAES), and is copyright (c) 2018-2021
# by the software owners: The Regents of the University of California, through
# Lawrence Berkeley National Laboratory,  National Technology & Engineering
# Solutions of Sandia, LLC, Carnegie Mellon University, West Virginia University
# Research Corporation, et al.  All rights reserved.
#
# Please see the files COPYRIGHT.md and LICENSE.md for full copyright and
# license information.
#################################################################################
"""
Phase equilibrium package for ammonia synthesis reaction using ideal liquid and vapor.

Author: Brandon Paul
Modified by: Norman Tran
"""
from pyomo.environ import units as pyunits

from idaes.models.properties.modular_properties.base.generic_reaction import (
    ConcentrationForm,
)
from idaes.models.properties.modular_properties.reactions.dh_rxn import constant_dh_rxn
from idaes.models.properties.modular_properties.reactions.rate_constant import arrhenius
from idaes.models.properties.modular_properties.reactions.rate_forms import (
    power_law_rate,
)


# For this example, the thermophysical properties are imported from the
# corresponding ideal property package, egprod_ideal.py

# Next, create the reaction property definition which describes the system on
# reactions to be modeled.
config_dict = {
    "base_units": {
        "time": pyunits.s,
        "length": pyunits.m,
        "mass": pyunits.kg,
        "amount": pyunits.mol,
        "temperature": pyunits.K,
    },
    "rate_reactions": {
        "R1": {
            "stoichiometry": {
                ("Vap", "hydrogen"): -3,
                ("Vap", "nitrogen"): -1,
                ("Vap", "ammonia"): 2,
            },
            "heat_of_reaction": constant_dh_rxn,
            "concentration_form": ConcentrationForm.molarity,
            "parameter_data": {  # Activation energy and heat of reaction
                # Elements of Chemical Reaction
                # Engineering 5th ed, Fogler, Example 11-2: Heat of Reaction (dh_rxn_ref)
                # Pg. 507 / PDF 542
                # Calculated using reference temperature: 298.15 K
                "reaction_order": {("Vap", "nitrogen"): 1},
                "dh_rxn_ref": (-92.22e3, pyunits.J / pyunits.mol),
            },
        }
    },
}
