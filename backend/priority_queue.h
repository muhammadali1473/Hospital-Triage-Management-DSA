#ifndef PRIORITY_QUEUE_H
#define PRIORITY_QUEUE_H

#include <vector>
#include <string>
#include "patient.h"

class PriorityQueue {
private:
    std::vector<Patient> heap;

    void heapifyUp(int index);
    void heapifyDown(int index);

public:
    PriorityQueue();
    
    void push(const Patient& patient);
    Patient pop();
    Patient peek() const;
    bool isEmpty() const;
    int size() const;
    const std::vector<Patient>& getPatients() const;

    // Persistence
    void loadFromFile(const std::string& filename);
    void saveToFile(const std::string& filename) const;
};

#endif // PRIORITY_QUEUE_H
