"""Nudged elastic band of a REKS state with DL-FIND.   pip install libdlfind"""
import numpy as np
import psi4
from libdlfind import dl_find
from libdlfind.callback import (
    dlf_get_gradient_wrapper,
    dlf_put_coords_wrapper,
    make_dlf_get_params,
)


def neb(method, frames, seeds, nimage, tolerance=4.5e-4, maxcycle=100):
    """Path of the state that si_reks_grad follows through frames (molecules: start, points between, end).
    seeds: orbital file of each frame. nimage: number of images, the climbing image included.
    DL-FIND writes files of fixed names (nebinfo, nebpath.xyz): one NEB per directory.
    Returns the energies and geometries (bohr) of all images, the climbing image last."""
    molecule = frames[0].clone()
    molecule.fix_com(True)
    molecule.fix_orientation(True)
    molecule.update_geometry()
    x0 = [frame.geometry().np.copy() for frame in frames]
    natom = molecule.natom()
    restart, images = {}, {}
    errors = []

    @dlf_get_gradient_wrapper
    def gradient(x, iimage, kiter):
        if errors:
            return 0.0, np.zeros_like(x)
        if iimage not in restart:
            # a new image starts from the orbitals of the nearest frame, later from its own
            restart[iimage] = seeds[int(np.argmin([np.linalg.norm(x - y) for y in x0]))]
        try:
            molecule.set_geometry(psi4.core.Matrix.from_array(np.array(x)))
            g, wfn = psi4.gradient(method, molecule=molecule, return_wfn=True, restart_file=restart[iimage])
        except Exception as error:
            # DL-FIND cannot be interrupted from here: a zero gradient ends it, then the error is raised
            print(f"reks_neb: {type(error).__name__}; stopping DL-FIND", flush=True)
            errors.append(error)
            return 0.0, np.zeros_like(x)
        wfn.to_file(f"neb_image{iimage}.wfn")
        restart[iimage] = f"neb_image{iimage}.wfn.npy"
        images[iimage] = (psi4.variable("CURRENT ENERGY"), np.array(x))
        return images[iimage][0], g.np

    # DL-FIND: frozen end points, L-BFGS (iopt 3) in Cartesian coordinates (icoord 120)
    spec = np.concatenate([np.ones(natom, dtype=int),
                           [round(molecule.Z(i)) for i in range(natom)],
                           np.zeros(natom, dtype=int)])
    between = np.concatenate([x.ravel() for x in x0[1:]])
    params = make_dlf_get_params(coords=x0[0], coords2=between, nframe=len(frames) - 1, nimage=nimage, tatoms=1,
                                 spec=spec, nz=natom, icoord=120, iopt=3, tolerance=tolerance,
                                 tolerance_e=tolerance / 450, maxcycle=maxcycle, printl=2)
    dl_find(nvarin=x0[0].size, nvarin2=between.size, nspec=spec.size, dlf_get_gradient=gradient,
            dlf_get_params=params, dlf_put_coords=dlf_put_coords_wrapper(lambda *args: None))
    if errors:
        raise errors[0]
    return [images[i] for i in sorted(images)]
