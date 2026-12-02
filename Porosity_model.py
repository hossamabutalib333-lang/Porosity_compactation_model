#Python script model porosity with depth
surface_Depth=0
Depth_increment=500
porosity=float(input("enter porosity value"))
compaction_decay_factor=0.00009
for Depth in range(0,3001,Depth_increment):
    porosity_r=porosity*(1-compaction_decay_factor*Depth)
    print(f"porosity_reduction_over_the_targeted_depth is {porosity_r}")
