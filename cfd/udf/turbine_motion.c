#include "udf.h"

#define ANGULAR_VELOCITY_X 50.0 // Define the angular velocity for the turbine

DEFINE_CG_MOTION(turbine_motion, dt, vel, omega, time, dtime)
{
    // You may choose to keep or remove these lines based on your requirements
    NV_S(vel, =, 0.0);    // Set velocity to zero
    NV_S(omega, =, 0.0);  // Set angular velocity to zero

    omega[0] = ANGULAR_VELOCITY_X; // Set angular velocity about the x-axis
}
