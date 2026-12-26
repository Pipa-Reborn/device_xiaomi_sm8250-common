#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)
from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)

blob_fixups: blob_fixups_user_type = {
    'system_ext/etc/init/wfdservice.rc': blob_fixup()
        .regex_replace(r'(start|stop) wfdservice\b', r'\1 wfdservice64'),
    'system_ext/lib64/libwfdservice.so': blob_fixup()
        .replace_needed('android.media.audio.common.types-V4-cpp.so', 'android.media.audio.common.types-V5-cpp.so'),
    'vendor/etc/init/init.mi_thermald.rc': blob_fixup()
        .regex_replace('.*seclabel u:r:mi_thermald:s0\n', ''),
    'vendor/etc/seccomp_policy/atfwd@2.0.policy': blob_fixup()
        .add_line_if_missing('gettid: 1'),
    'vendor/lib64/libril-qc-hal-qmi.so': blob_fixup()
        .binary_regex_replace(b'ro.product.vendor.device', b'ro.vendor.radio.midevice'),
    'vendor/lib64/libwvhidl.so': blob_fixup()
        .add_needed('libcrypto_shim.so'),
    'vendor/lib64/mediadrm/libwvdrmengine.so': blob_fixup()
        .add_needed('libcrypto_shim.so'),
    (
        'vendor/lib/libacdbloader.so',
        'vendor/lib/libadsprpc.so',
        'vendor/lib/libcdsprpc.so',
        'vendor/lib/libfastcvopt.so',
        'vendor/lib/libgsl.so',
        'vendor/lib/libgsl_c2d.so',
        'vendor/lib/libmdsprpc.so',
        'vendor/lib/libscveCommon.so',
        'vendor/lib/libsdsprpc.so',
        'vendor/lib/libvpplibrary.so',
        'vendor/lib/libwfdcommonutils_proprietary.so',
        'vendor/lib/libwfdutils_proprietary.so',
        'vendor/lib64/hw/vendor.qti.hardware.qteeconnector@1.0-impl.so',
        'vendor/lib64/libadsprpc.so',
        'vendor/lib64/libcdsprpc.so',
        'vendor/lib64/libcdsprpc_system.so',
        'vendor/lib64/libcpion.so',
        'vendor/lib64/libfastcvopt.so',
        'vendor/lib64/libgsl.so',
        'vendor/lib64/lib-imsvtcore.so',
        'vendor/lib64/libkeymasterdeviceutils.so',
        'vendor/lib64/libmdsprpc.so',
        'vendor/lib64/libQSEEComAPI.so',
        'vendor/lib64/libscveCommon.so',
        'vendor/lib64/libsdsprpc.so',
        'vendor/lib64/libsecureui.so',
        'vendor/lib64/libspcom.so',
        'vendor/lib64/libvpplibrary.so',
    ): blob_fixup()
        .replace_needed('libion.so', 'libion_heaps.so'),
    'vendor/etc/seccomp_policy/codec2.vendor.base-arm.policy': blob_fixup()
        .regex_replace(r'mremap: arg3 == 3\n', 'mremap: arg3 == 3 || arg3 == MREMAP_MAYMOVE\n'),
    ('vendor/lib/libC2D2.so', 'vendor/lib/libc2d30_bltlib.so'): blob_fixup()
        .replace_needed('libgsl.so', 'libgsl_c2d.so'),
}  # fmt: skip


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    (
        'com.qualcomm.qti.dpm.api@1.0',
        'libmmosal',
        'vendor.qti.hardware.wifidisplaysession@1.0',
        'vendor.qti.imsrtpservice@3.0',
    ): lib_fixup_vendor_suffix,
}

namespace_imports = [
    'device/xiaomi/sm8250-common',
    'hardware/dolby',
    'hardware/qcom-caf/sm8250-6.12',
    'hardware/qcom-caf/wlan',
    'hardware/xiaomi',
    'vendor/qcom/opensource/commonsys-intf/display',
    'vendor/qcom/opensource/commonsys/display',
    'vendor/qcom/opensource/dataservices',
    'vendor/qcom/opensource/display',
    'vendor/xiaomi/sm8250-common',
]

module = ExtractUtilsModule(
    'sm8250-common',
    'xiaomi',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

module.add_proprietary_file('proprietary-files-phone.txt').add_copy_files_guard(
    'TARGET_IS_TABLET', 'true', invert=True
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
