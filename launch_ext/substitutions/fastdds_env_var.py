import os
from launch.substitution import Substitution

# Distros shipping Fast DDS 2.x. Anything else is assumed to ship 3.x or newer.
FASTDDS_2_DISTROS = ["humble", "iron", "jazzy"]


class FastDDSEnvVar(Substitution):
    """Substitution that returns the appropriate FastDDS environment variable name.

    Returns "FASTRTPS_DEFAULT_PROFILES_FILE" for distributions on Fast DDS 2.x
    (Jazzy and older), "FASTDDS_DEFAULT_PROFILES_FILE" otherwise.
    """

    def perform(self, context):
        """Return the appropriate env var name based on ROS_DISTRO."""
        return get_fastdds_default_profile_env_var()

    def describe(self):
        return "FastDDSEnvVar()"


def get_fastdds_default_profile_env_var() -> str:
    """Get the appropriate FastDDS environment variable name.

    Returns:
        str: "FASTRTPS_DEFAULT_PROFILES_FILE" for distributions on Fast DDS 2.x
             (Jazzy and older), "FASTDDS_DEFAULT_PROFILES_FILE" otherwise.

    Example:
        env_var = get_fastdds_default_profile_env_var()
        os.environ[env_var] = "/path/to/profile.xml"
    """
    return (
        "FASTRTPS_DEFAULT_PROFILES_FILE"
        if os.environ.get("ROS_DISTRO") in FASTDDS_2_DISTROS
        else "FASTDDS_DEFAULT_PROFILES_FILE"
    )
