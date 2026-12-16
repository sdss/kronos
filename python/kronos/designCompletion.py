#!/usr/bin/env python

import os

import yaml
import numpy as np


class checkCompletion(object):
    """completion checkers
    """

    def __init__(self, apSN2=None, epoch_apSN2=None,
                 bSN2=None, epoch_bSN2=None,
                 rSN2=None, epoch_rSN2=None):
        if apSN2 is None:
            assert bSN2 is not None, "must specify sn2"
            assert rSN2 is not None, "must specify sn2"
            assert epoch_bSN2 is not None, "must specify sn2"
            assert epoch_rSN2 is not None, "must specify sn2"

        self.apSN2 = apSN2
        self.bSN2 = bSN2
        self.rSN2 = rSN2
        self.epoch_apSN2 = epoch_apSN2
        self.epoch_bSN2 = epoch_bSN2
        self.epoch_rSN2 = epoch_rSN2

    def design(self, ap=None, b=None, r=None):
        # epects summed sn2 for a design
        if self.apSN2:
            if ap > self.apSN2:
                return True
        else:
            if b >= self.bSN2 and r >= self.rSN2:
                return True

    def epoch(self, ap=None, b=None, r=None, N=1, partial=False):
        # N for e.g. dark faint completion scales with N exposures
        scale = N
        if partial:
            scale = 0.9 * scale
        if self.apSN2:
            if np.sum(ap) > self.epoch_apSN2 * scale:
                return True
        else:
            bSN2 = np.sum(b)
            rSN2 = np.sum(r)
            if bSN2 > self.epoch_bSN2 * scale and rSN2 > self.epoch_rSN2 * scale:
                return True


user_reqs = os.path.expanduser('~/.sn_reqs.yml')

if os.path.exists(user_reqs):
    reqs_file = user_reqs
else:
    prod_dir = os.path.abspath(__file__).split("/designCompletion.py")[0]
    reqs_file = os.path.join(prod_dir, 'etc', 'sn_reqs.yml')

reqs = yaml.load(open(reqs_file), Loader=yaml.FullLoader)

bright_time = checkCompletion(**reqs["bright_time"])

dark_trigger = checkCompletion(**reqs["dark_plane"])

dark_rm = checkCompletion(**reqs["dark_rm"])

checker = {
    "bright_time": bright_time,
    "dark_plane": dark_trigger,
    "dark_rm": dark_rm,
}
