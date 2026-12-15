$p="C:\Users\Fabian\lidl-blender\feuerwerk-test\feuerwerk_test.py"
$t=[IO.File]::ReadAllText($p)
$NL=[char]10
$pairs=@(
 @('stick_l, head_mat, motor_mat):',('stick_l, head_mat, motor_mat, fuse_cap=False):')),
 @('    cyl(bm, 0.12 * c, 0.12 * c, (z_noz0 - 2.5) * c, z_noz0 * c, 6, 5, uv)',('    cyl(bm, 0.12 * c, 0.12 * c, (z_noz0 - 2.5) * c, z_noz0 * c, 6, 5, uv)'+$NL+'    if fuse_cap: cyl(bm, 0.35 * c, 0.35 * c, (z_noz0 - 3.3) * c, (z_noz0 - 1.8) * c, 10, 3, uv)   # rote Kappe ueber der Lunte (Phantom)')),
 @('    # stumpfe, gerundete Spitze',('    if cone_h <= 0: cyl(bm, head_r * c, 0, z_head1 * c, (z_head1 + 0.05) * c, 12, 1, uv)   # Phantom: oben flach, keine Kappe'+$NL+'    # stumpfe, gerundete Spitze (nur Ghost)')),
 @('    cyl(bm, head_r * c, (head_r - 0.15) * c,',('    if cone_h > 0: cyl(bm, head_r * c, (head_r - 0.15) * c,')),
 @('    cyl(bm, (head_r - 0.15) * c, head_r * 0.6 * c,',('    if cone_h > 0: cyl(bm, (head_r - 0.15) * c, head_r * 0.6 * c,')),
 @('    cyl(bm, head_r * 0.6 * c, 0, (z_head1',('    if cone_h > 0: cyl(bm, head_r * 0.6 * c, 0, (z_head1')),
 @('PHANTOM = dict(head_r=1.3, cone_h=2.2,',('PHANTOM = dict(head_r=1.3, cone_h=0.0,')),
 @('motor_mat=motor_s, **PHANTOM)[0]',('motor_mat=motor_s, fuse_cap=True, **PHANTOM)[0]'))
)
foreach($q in $pairs){ $c=([regex]::Matches($t,[regex]::Escape($q[0]))).Count; Write-Output "$c"; $t=$t.Replace($q[0],$q[1]) }
[IO.File]::WriteAllText($p,$t)
