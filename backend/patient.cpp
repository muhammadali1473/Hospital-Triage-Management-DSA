#include "patient.h"
#include <sstream>
#include <iomanip>
#include <random>
#include <chrono>

// Helper to generate unique random ID (numeric only)
std::string generateId()
{
    // Use high-resolution clock for better seeding
    auto now = std::chrono::high_resolution_clock::now();
    auto seed = std::chrono::duration_cast<std::chrono::nanoseconds>(now.time_since_epoch()).count();
    
    // Combine with random device for additional entropy
    std::random_device rd;
    seed ^= rd();
    
    // Create a new generator with the combined seed for each ID
    std::mt19937 gen(static_cast<unsigned int>(seed));
    std::uniform_int_distribution<> dis(0, 9); // Only digits 0-9

    std::string s;
    s.reserve(8);
    for (int i = 0; i < 8; ++i)
    {
        s += std::to_string(dis(gen));
    }
    return s;
}

Patient::Patient() : age(0), severity(0), arrivalTime(0) {}

Patient::Patient(std::string n, int a, int s)
    : name(n), age(a), severity(s)
{
    id = generateId();
    arrivalTime = time(nullptr);
}

Patient::Patient(std::string n, int a, int s, std::string i, time_t t)
    : name(n), age(a), severity(s), id(i), arrivalTime(t) {}

bool Patient::operator<(const Patient &other) const
{
    if (severity != other.severity)
    {
        return severity < other.severity; // Higher severity = Higher priority
    }
    return arrivalTime > other.arrivalTime; // Earlier arrival = Higher priority (smaller time value)
}
