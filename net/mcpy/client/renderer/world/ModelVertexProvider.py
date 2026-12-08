
def getNY(uv0, uv1, uv2, uv3, x0=0, y0=0, z0=0, x1=1, y1=1, z1=1, x_offset=0, y_offset=0, z_offset=0, size_x=1, size_y=1, size_z=1):
    return [
        x1 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 0, -1, 0,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv1, 0, -1, 0,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 0, -1, 0,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 0, -1, 0,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 0, -1, 0,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv3, 0, -1, 0
    ]


def getPY(uv0, uv1, uv2, uv3, x0=0, y0=0, z0=0, x1=1, y1=1, z1=1, x_offset=0, y_offset=0, z_offset=0, size_x=1, size_y=1, size_z=1):
    return [
        x0 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 0, 1, 0,
        x1 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv1, 0, 1, 0,
        x1 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 0, 1, 0,
        x0 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 0, 1, 0,
        x1 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 0, 1, 0,
        x0 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv3, 0, 1, 0
    ]


def getNX(uv0, uv1, uv2, uv3, x0=0, y0=0, z0=0, x1=1, y1=1, z1=1, x_offset=0, y_offset=0, z_offset=0, size_x=1, size_y=1, size_z=1):
    return [
        x0 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv0, -1, 0, 0,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv1, -1, 0, 0,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv2, -1, 0, 0,
        x0 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv0, -1, 0, 0,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv2, -1, 0, 0,
        x0 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv3, -1, 0, 0
    ]


def getPX(uv0, uv1, uv2, uv3, x0=0, y0=0, z0=0, x1=1, y1=1, z1=1, x_offset=0, y_offset=0, z_offset=0, size_x=1, size_y=1, size_z=1):
    return [
        x1 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 1, 0, 0,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv1, 1, 0, 0,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 1, 0, 0,
        x1 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 1, 0, 0,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 1, 0, 0,
        x1 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv3, 1, 0, 0
    ]


def getNZ(uv0, uv1, uv2, uv3, x0=0, y0=0, z0=0, x1=1, y1=1, z1=1, x_offset=0, y_offset=0, z_offset=0, size_x=1, size_y=1, size_z=1):
    return [
        x1 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv0, 0, 0, -1,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv1, 0, 0, -1,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 0, 0, -1,
        x1 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv0, 0, 0, -1,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z0 * size_z + z_offset, *uv2, 0, 0, -1,
        x0 * size_x + x_offset, y1 * size_y + y_offset, z0 * size_z + z_offset, *uv3, 0, 0, -1
    ]


def getPZ(uv0, uv1, uv2, uv3, x0=0, y0=0, z0=0, x1=1, y1=1, z1=1, x_offset=0, y_offset=0, z_offset=0, size_x=1, size_y=1, size_z=1):
    return [
        x0 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 0, 0, 1,
        x0 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv1, 0, 0, 1,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv2, 0, 0, 1,
        x0 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv0, 0, 0, 1,
        x1 * size_x + x_offset, y0 * size_y + y_offset, z1 * size_z + z_offset, *uv2, 0, 0, 1,
        x1 * size_x + x_offset, y1 * size_y + y_offset, z1 * size_z + z_offset, *uv3, 0, 0, 1
    ]
