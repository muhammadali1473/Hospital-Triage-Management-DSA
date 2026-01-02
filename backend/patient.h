#ifndef PATIENT_H
#define PATIENT_H

#include <string>
#include <ctime>
#include <iostream>

class Patient {
public:
    std::string name;
    int age;
    std::string id;
    int severity; // 1-5, 5 is critical
    time_t arrivalTime;

    Patient();
    Patient(std::string name, int age, int severity);
    Patient(std::string name, int age, int severity, std::string id, time_t arrivalTime);

    // Overload < operator for priority queue comparisons
    // Returns true if this patient has LOWER priority than other
    bool operator<(const Patient& other) const;

    std::string toJson() const;
    static Patient fromJson(const std::string& json);
};

#endif // PATIENT_H
