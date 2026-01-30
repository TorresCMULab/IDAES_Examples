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
Phase equilibrium package for Ethylene Oxide hydrolysis to Ethylene Glycol
using ideal liquid and vapor.

Author: Brandon Paul
"""
# Import Python libraries
import logging

# Import Pyomo units
from pyomo.environ import units as pyunits

# Import IDAES cores
from idaes.core import LiquidPhase, VaporPhase, Component
from idaes.core.base.phases import PhaseType as PT

# from idaes.models.properties.modular_properties.state_definitions import FpcTP
from idaes.models.properties.modular_properties.state_definitions import FcTP

from idaes.models.properties.modular_properties.eos.ideal import Ideal
from idaes.models.properties.modular_properties.phase_equil.forms import fugacity
from idaes.models.properties.modular_properties.pure.Perrys import Perrys
from idaes.models.properties.modular_properties.pure.RPP4 import (
    RPP4,
)  # Prop of Gas and Liquid
from idaes.models.properties.modular_properties.pure.NIST import NIST

# Set up logger
_log = logging.getLogger(__name__)


# ---------------------------------------------------------------------
# Configuration dictionary for an ideal components

# [1] RPP4 ==  # Prop of Gas and Liquid

# Data Sources:
# [1] The Properties of Gases and Liquids (1987)
#     4th edition, Chemical Engineering Series - Robert C. Reid
# [2] Perry's Chemical Engineers' Handbook 7th Ed.
# [3] NIST Chemistry WebBook, https://webbook.nist.gov/chemistry/
#     Retrieved 23rd September, 2021
# [4] B. Ruscic and D. H. Bross, Active Thermochemical Tables (ATcT)
#     values based on ver. 1.122r of the Thermochemical Network (2021);
#     available at ATcT.anl.gov
# [5] CRC Handbook of Chemistry and Physics, 97th Ed., W.M. Haynes
# [6] Journal of Physical and Chemical Reference Data 20, 1157
#     (1991); https:// doi.org/10.1063/1.555899

config_dict = {
    # Specifying components
    "components": {
        "hydrogen": {
            "type": Component,
            "elemental_composition": {"H": 2},
            "enth_mol_ig_comp": RPP4,
            "pressure_sat_comp": RPP4,
            "entr_mol_ig_comp": RPP4,
            "valid_phase_types": [PT.vaporPhase],
            "phase_equilibrium_form": {("Vap", "Liq"): fugacity},
            "parameter_data": {
                "mw": (2.016e-3, pyunits.kg / pyunits.mol),  # [1] PDF 678
                "pressure_crit": (13.0e5, pyunits.Pa),  # [1] PDF 678
                "temperature_crit": (33.2, pyunits.K),  # [1] PDF 678
                "cp_mol_ig_comp_coeff": {  # CPVAP Column
                    "A": (0, pyunits.J / pyunits.mol / pyunits.K),  # [1]
                    "B": (0, pyunits.J / pyunits.mol / pyunits.K**2),
                    "C": (0, pyunits.J / pyunits.mol / pyunits.K**3),
                    "D": (0, pyunits.J / pyunits.mol / pyunits.K**4),
                },
                "enth_mol_form_vap_comp_ref": (  # del Hf gas/vapor
                    0,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "entr_mol_form_vap_comp_ref": (  # standard entropy gas @ 1 bar
                    130.68,
                    pyunits.J / pyunits.mol / pyunits.K,
                ),  # [3]
                "pressure_sat_comp_coeff": {  # VP COLUMN - PDF 678
                    "A": (0, None),  # [1]
                    "B": (0, None),
                    "C": (0, None),
                    "D": (0, None),
                },
            },
        },
        "nitrogen": {
            "type": Component,
            "elemental_composition": {"N": 2},
            "enth_mol_ig_comp": RPP4,
            "entr_mol_ig_comp": RPP4,
            "pressure_sat_comp": RPP4,
            "valid_phase_types": [PT.vaporPhase],
            "parameter_data": {
                "mw": (28.013e-3, pyunits.kg / pyunits.mol),  # [1] PDF 678
                "pressure_crit": (33.9e5, pyunits.Pa),  # [1] PDF 678
                "temperature_crit": (126.2, pyunits.K),  # [1] PDF 678
                "cp_mol_ig_comp_coeff": {  # CPVAP Column
                    "A": (3.115e1, pyunits.J / pyunits.mol / pyunits.K),  # [1] PDF 678
                    "B": (-1.357e-2, pyunits.J / pyunits.mol / pyunits.K**2),
                    "C": (2.68e-5, pyunits.J / pyunits.mol / pyunits.K**3),
                    "D": (-1.168e-8, pyunits.J / pyunits.mol / pyunits.K**4),
                },
                "enth_mol_form_liq_comp_ref": (  # del Hf condensed phase / liq phase
                    0,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "enth_mol_form_vap_comp_ref": (  # del Hf gas/vapor
                    0,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "entr_mol_form_vap_comp_ref": (  # standard entropy gas @ 1 bar
                    191.61,
                    pyunits.J / pyunits.mol / pyunits.K,
                ),  # [3]
                "pressure_sat_comp_coeff": {  # VP COLUMN - PDF 678
                    "A": (-6.097, None),  # [1]
                    "B": (1.1367, None),
                    "C": (-1.041, None),
                    "D": (-1.933, None),
                },
            },
        },
        "methane": {
            "type": Component,
            "elemental_composition": {"C": 1, "H": 4},
            "enth_mol_ig_comp": RPP4,
            "entr_mol_ig_comp": RPP4,
            "pressure_sat_comp": RPP4,
            "valid_phase_types": [PT.vaporPhase],
            "parameter_data": {
                "mw": (16.043e-3, pyunits.kg / pyunits.mol),  # [1] PDF 678
                "pressure_crit": (46e5, pyunits.Pa),  # [1] PDF 678
                "temperature_crit": (190.4, pyunits.K),  # [1] PDF 678
                "cp_mol_ig_comp_coeff": {  # CPVAP Column
                    "A": (1.925e1, pyunits.J / pyunits.mol / pyunits.K),  # [1] PDF 678
                    "B": (5.213e-2, pyunits.J / pyunits.mol / pyunits.K**2),
                    "C": (1.197e-5, pyunits.J / pyunits.mol / pyunits.K**3),
                    "D": (-1.132e-8, pyunits.J / pyunits.mol / pyunits.K**4),
                },
                "enth_mol_form_liq_comp_ref": (  # del Hf condensed phase / liq phase
                    0,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "enth_mol_form_vap_comp_ref": (  # del Hf gas/vapor
                    -74.5e3,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "entr_mol_form_vap_comp_ref": (  # standard entropy gas @ 1 bar
                    186.25,
                    pyunits.J / pyunits.mol / pyunits.K,
                ),  # [3]
                "pressure_sat_comp_coeff": {  # VP COLUMN - PDF 678
                    "A": (-6.00435, None),  # [1]
                    "B": (1.1885, None),
                    "C": (-0.834, None),
                    "D": (-1.228, None),
                },
            },
        },
        "argon": {
            "type": Component,
            "elemental_composition": {"AR": 1},
            "enth_mol_ig_comp": RPP4,
            "pressure_sat_comp": RPP4,
            "entr_mol_ig_comp": RPP4,
            "valid_phase_types": [PT.vaporPhase],
            "parameter_data": {
                "mw": (39.948e-3, pyunits.kg / pyunits.mol),  # [1] PDF 678
                "pressure_crit": (48.7e5, pyunits.Pa),  # [1] PDF 678
                "temperature_crit": (150.8, pyunits.K),  # [1] PDF 678
                "cp_mol_ig_comp_coeff": {  # CPVAP Column
                    "A": (2.08e1, pyunits.J / pyunits.mol / pyunits.K),  # [1] PDF 678
                    "B": (0, pyunits.J / pyunits.mol / pyunits.K**2),
                    "C": (0, pyunits.J / pyunits.mol / pyunits.K**3),
                    "D": (0, pyunits.J / pyunits.mol / pyunits.K**4),
                },
                "enth_mol_form_vap_comp_ref": (  # del Hf gas/vapor
                    0,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "entr_mol_form_vap_comp_ref": (  # standard entropy gas @ 1 bar
                    154.84,
                    pyunits.J / pyunits.mol / pyunits.K,
                ),  # [3]
                "pressure_sat_comp_coeff": {  # VP COLUMN - PDF 678
                    "A": (-5.90501, None),  # [1]
                    "B": (1.12627, None),
                    "C": (-0.76787, None),
                    "D": (-1.62721, None),
                },
            },
        },
        "carbon_monoxide": {
            "type": Component,
            "elemental_composition": {"C": 1, "O": 1},
            "enth_mol_ig_comp": RPP4,
            "pressure_sat_comp": RPP4,
            "entr_mol_ig_comp": RPP4,
            "valid_phase_types": [PT.vaporPhase],
            "parameter_data": {
                "mw": (28.01e-3, pyunits.kg / pyunits.mol),  # [1] PDF 678
                "pressure_crit": (35e5, pyunits.Pa),  # [1] PDF 678
                "temperature_crit": (132.9, pyunits.K),  # [1] PDF 678
                "cp_mol_ig_comp_coeff": {  # CPVAP Column
                    "A": (3.087e1, pyunits.J / pyunits.mol / pyunits.K),  # [1] PDF 678
                    "B": (-1.284e-2, pyunits.J / pyunits.mol / pyunits.K**2),
                    "C": (2.789e-5, pyunits.J / pyunits.mol / pyunits.K**3),
                    "D": (-1.272e-8, pyunits.J / pyunits.mol / pyunits.K**4),
                },
                "enth_mol_form_vap_comp_ref": (  # del Hf gas/vapor
                    -110.53e3,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "entr_mol_form_vap_comp_ref": (  # standard entropy gas @ 1 bar
                    197.66,
                    pyunits.J / pyunits.mol / pyunits.K,
                ),  # [3]
                "pressure_sat_comp_coeff": {  # VP COLUMN - PDF 678
                    "A": (-6.20798, None),  # [1]
                    "B": (1.127885, None),
                    "C": (-1.34533, None),
                    "D": (-2.56842, None),
                },
            },
        },
        # Ammonia is Vap/Liq
        "ammonia": {
            "type": Component,
            "elemental_composition": {"N": 1, "H": 3},
            "enth_mol_ig_comp": RPP4,
            "pressure_sat_comp": RPP4,
            "entr_mol_ig_comp": RPP4,
            "valid_phase_types": [PT.vaporPhase, PT.liquidPhase],
            "parameter_data": {
                "mw": (17.031e-3, pyunits.kg / pyunits.mol),  # [1] PDF 678
                "pressure_crit": (113.5e5, pyunits.Pa),  # [1] PDF 678
                "temperature_crit": (405.5, pyunits.K),  # [1] PDF 678
                "cp_mol_ig_comp_coeff": {  # CPVAP Column
                    "A": (2.731e1, pyunits.J / pyunits.mol / pyunits.K),  # [1] PDF 678
                    "B": (2.383e-2, pyunits.J / pyunits.mol / pyunits.K**2),
                    "C": (1.707e-5, pyunits.J / pyunits.mol / pyunits.K**3),
                    "D": (-1.185e-8, pyunits.J / pyunits.mol / pyunits.K**4),
                },
                "enth_mol_form_liq_comp_ref": (  # del Hf condensed phase / liq phase
                    0,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "enth_mol_form_vap_comp_ref": (  # del Hf gas/vapor
                    -45.9e3,
                    pyunits.J / pyunits.mol,
                ),  # [3]
                "entr_mol_form_vap_comp_ref": (  # standard entropy gas @ 1 bar
                    192.77,
                    pyunits.J / pyunits.mol / pyunits.K,
                ),  # [3]
                "pressure_sat_comp_coeff": {  # VP COLUMN - PDF 678
                    "A": (45.327, None),  # [1]
                    "B": (4104.67, None),
                    "C": (-5.146, None),
                    "D": (615, None),
                },
            },
        },
    },
    # Specifying phases
    "phases": {
        "Vap": {"type": VaporPhase, "equation_of_state": Ideal},
    },
    # Set base units of measurement
    "base_units": {
        "time": pyunits.s,
        "length": pyunits.m,
        "mass": pyunits.kg,
        "amount": pyunits.mol,
        "temperature": pyunits.K,
    },
    # Specifying state definition
    "state_definition": FcTP,
    "state_bounds": {
        # (lower, nominal, upper)
        "flow_mol_comp": (0, 1500, 6000, pyunits.mol / pyunits.s),
        "temperature": (273.15, 298.15, 800, pyunits.K),
        "pressure": (0, 1e5, 3e7, pyunits.Pa),
    },
    "pressure_ref": (1e5, pyunits.Pa),
    "temperature_ref": (298.15, pyunits.K),
}
