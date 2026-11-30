import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/mixreel-script'
sys.path.insert(0, str(SKILL / 'scripts'))
EXAMPLE = SKILL / 'assets/previs-scene.example.json'

try:
    import numpy  # noqa: F401
    import PIL  # noqa: F401
    HAVE_IMAGING = True
except ImportError:
    HAVE_IMAGING = False


@unittest.skipUnless(HAVE_IMAGING, 'numpy/Pillow unavailable')
class PrevisTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_raster_backend_renders_plan_frames_and_sheets(self):
        out = self.root / 'out'
        run = subprocess.run([sys.executable, str(SKILL / 'scripts/previs.py'), str(EXAMPLE), '--out', str(out),
                              '--backend', 'raster', '--shots', 'S02,S03'], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        for name in ['plan.png', 'storyboard.png', 'review.png', 'shots/S02_start.png', 'shots/S03_end.png']:
            self.assertTrue((out / name).is_file(), name)
        manifest = json.loads((out / 'previs.json').read_text())
        self.assertEqual(manifest['backend'], 'raster')
        self.assertTrue(manifest['rough'])
        self.assertEqual([f['shot'] for f in manifest['frames']], ['S02', 'S02', 'S03', 'S03'])

    def test_auto_stops_when_blender_is_missing(self):
        import previs
        original = previs.find_blender
        previs.find_blender = lambda *a: None
        argv = sys.argv
        sys.argv = ['previs.py', str(EXAMPLE), '--out', str(self.root / 'out')]
        try:
            with self.assertRaises(SystemExit) as stop:
                previs.main()
            self.assertEqual(stop.exception.code, 3)
        finally:
            previs.find_blender = original
            sys.argv = argv

    def test_keys_carry_over_and_gaze_turns_the_actor(self):
        import previs_scene as ps
        scene = ps.load(EXAMPLE)
        host = ps.states(scene, 6.0)['Host']
        self.assertAlmostEqual(host['pos'][1], 0.5)
        specialist = ps.states(scene, 6.0)['Specialist']['pos']
        # Facing the specialist means the local +Y axis points at the specialist.
        yaw = ps._yaw_toward(host['pos'], specialist)
        self.assertAlmostEqual(host['yaw'], yaw, places=4)

    def test_film_places_every_piece_as_the_renders_do(self):
        import numpy as np
        import previs_scene as ps
        scene = ps.load(EXAMPLE)
        fps, count, pieces, cameras = ps.film(scene)
        self.assertEqual(count, 168)
        self.assertEqual([k for k, _ in cameras['S03']][0], 120)

        def rows(meshes):
            v = np.concatenate([m for m in meshes]).round(6)
            return v[np.lexsort(v.T[::-1])]

        # Frame 130 is inside S03, the specialist's point of view.
        for k, pov in [(80, None), (130, 'Specialist')]:
            placed = [p['vertices'] @ p['matrices'][k][:3, :3].T + p['matrices'][k][:3, 3]
                      for p in pieces.values() if p['matrices'][k] is not None]
            expected = [v for _, v, _, _ in ps.scene_meshes(scene, k / fps, pov=pov)]
            np.testing.assert_allclose(rows(placed), rows(expected), atol=1e-6)

    def test_duplicate_ids_are_rejected(self):
        import previs_scene as ps
        scene = json.loads(EXAMPLE.read_text())
        scene['props'].append(dict(scene['props'][0]))
        with self.assertRaises(ps.SceneError):
            ps.check(scene)

    def test_invalid_interp_mode_rejected(self):
        import previs_scene as ps
        scene = json.loads(EXAMPLE.read_text())
        scene['actors'][0]['keys'][0]['interp'] = 'bounce'
        with self.assertRaises(ps.SceneError):
            ps.check(scene)

    def test_articulated_rig_interp_and_multi_key_camera(self):
        import numpy as np
        import previs_scene as ps
        scene = {
            'name': 'Articulated dynamic test',
            'fps': 12,
            'frame': {'width': 108, 'height': 192},
            'floor': {'center': [0, 0], 'size': [8, 8], 'grid': 0},
            'props': [
                {'id': 'arrow', 'color': '#d9534f',
                 'keys': [
                     {'t': 0.0, 'pos': [-1.0, 0.0, 1.4], 'scale': 1.0, 'visible': True},
                     {'t': 0.5, 'pos': [1.0, 0.0, 1.4], 'scale': 1.0, 'visible': True, 'interp': 'linear'},
                     {'t': 1.0, 'pos': [1.0, 0.0, 1.4], 'scale': 0.0, 'visible': False, 'interp': 'ease_out'},
                 ],
                 'parts': [{'box': {'center': [0, 0, 0], 'size': [0.5, 0.06, 0.06]}}]}
            ],
            'actors': [
                {'id': 'Hero', 'color': '#4a90d9', 'height': 1.8, 'breath': {'amp': 1.2, 'freq': 0.5},
                 'shivers': [{'t': 0.2, 'duration': 0.3, 'roll': 2.0}],
                 'keys': [
                     {'t': 0.0, 'pos': [0, 0, 0], 'yaw': 0, 'torso_yaw': 0, 'head_yaw': 0, 'left_arm': 10, 'right_elbow': 20},
                     {'t': 1.0, 'pos': [0, 0.6, 0], 'yaw': 20, 'torso_yaw': 15, 'head_yaw': 30, 'left_arm': 45, 'right_elbow': 60, 'interp': 'ease_out'},
                 ]}
            ],
            'shots': [
                {'id': 'S01', 'start': 0.0, 'end': 1.0, 'vfov': 45, 'drift': 0.02,
                 'shakes': [{'t': 0.4, 'duration': 0.2, 'amp': 0.05}],
                 'camera': {'keys': [
                     {'t': 0.0, 'pos': [0, -3.5, 1.5], 'look': [0, 0, 1.4], 'vfov': 45},
                     {'t': 0.5, 'pos': [0.6, -2.8, 1.5], 'look': [0, 0.2, 1.4], 'vfov': 38, 'interp': 'linear'},
                     {'t': 1.0, 'pos': [0.8, -2.2, 1.6], 'look': [0, 0.6, 1.4], 'vfov': 35, 'interp': 'ease_out'},
                 ]}}
            ],
        }
        ps.check(scene)
        # Linear prop motion hits exact midpoint at t = 0.25.
        st_mid = ps.states(scene, 0.25)
        self.assertAlmostEqual(st_mid['arrow']['pos'][0], 0.0, places=5)
        # Prop hides at t = 1.0 when scale hits 0 and visible is False.
        self.assertEqual(ps.prop_parts(scene['props'][0], ps.states(scene, 1.0)['arrow']), [])
        # Camera keys interpolate vfov and apply shake/drift cleanly.
        cam = ps.camera_at(scene['shots'][0], 0.5)
        self.assertAlmostEqual(cam['vfov'], 38.0, places=4)
        # film() and scene_meshes() agree on articulated rig placement.
        fps, count, pieces, _ = ps.film(scene, show_grid=False)
        self.assertEqual(count, 12)
        def rows(meshes):
            v = np.concatenate([m for m in meshes]).round(6)
            return v[np.lexsort(v.T[::-1])]
        k = 4
        placed = [p['vertices'] @ p['matrices'][k][:3, :3].T + p['matrices'][k][:3, 3]
                  for p in pieces.values() if p['matrices'][k] is not None]
        expected = [v for _, v, _, _ in ps.scene_meshes(scene, k / fps, show_grid=False)]
        np.testing.assert_allclose(rows(placed), rows(expected), atol=1e-6)

    @unittest.skipUnless(shutil.which('ffmpeg'), 'ffmpeg unavailable')
    def test_raster_backend_renders_clean_dynamic_video_and_sheet(self):
        scene = {
            'name': 'Dynamic video smoke test',
            'fps': 6,
            'frame': {'width': 108, 'height': 192},
            'floor': {'center': [0, 0], 'size': [6, 6], 'grid': 1.0},
            'actors': [
                {'id': 'Host', 'color': '#a661b8', 'breath': {'amp': 1.0},
                 'keys': [
                     {'t': 0.0, 'pos': [0, 0, 0], 'yaw': 0, 'head_yaw': -15},
                     {'t': 1.0, 'pos': [0, 0.4, 0], 'yaw': 15, 'head_yaw': 20, 'interp': 'ease_out'},
                 ]}
            ],
            'shots': [
                {'id': 'S01', 'start': 0.0, 'end': 1.0, 'vfov': 45,
                 'camera': {'keys': [
                     {'t': 0.0, 'pos': [0, -3.2, 1.5], 'look': [0, 0, 1.4]},
                     {'t': 1.0, 'pos': [0.4, -2.6, 1.5], 'look': [0, 0.4, 1.4]},
                 ]}}
            ],
        }
        scene_path = self.root / 'dyn.json'
        scene_path.write_text(json.dumps(scene))
        out = self.root / 'dyn_out'
        run = subprocess.run(
            [sys.executable, str(SKILL / 'scripts/previs.py'), str(scene_path), '--out', str(out),
             '--backend', 'raster', '--video', 'previs.mp4'],
            capture_output=True, text=True,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertTrue((out / 'previs.mp4').is_file())
        self.assertTrue((out / 'previs-sheet.jpg').is_file())
        self.assertTrue((out / 'plan.png').is_file())
        self.assertFalse((out / '.previs_frames').exists())
        manifest = json.loads((out / 'previs.json').read_text())
        self.assertEqual(manifest['video'], 'previs.mp4')
        self.assertEqual(manifest['video_sheet'], 'previs-sheet.jpg')


if __name__ == '__main__':
    unittest.main()
