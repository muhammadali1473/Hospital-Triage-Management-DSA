#include "priority_queue.h"
#include "json_utils.h"
#include <fstream>
#include <stdexcept>
#include <algorithm>

PriorityQueue::PriorityQueue() {}

void PriorityQueue::heapifyUp(int index) {
    if (index == 0) return;
    int parentIndex = (index - 1) / 2;
    
    // Max-Heap: Parent should be greater than child
    // Our operator< returns true if LHS has LOWER priority than RHS
    // So if heap[parentIndex] < heap[index], parent has lower priority, so swap
    if (heap[parentIndex] < heap[index]) {
        std::swap(heap[parentIndex], heap[index]);
        heapifyUp(parentIndex);
    }
}

void PriorityQueue::heapifyDown(int index) {
    int leftChild = 2 * index + 1;
    int rightChild = 2 * index + 2;
    int largest = index;

    if (leftChild < heap.size() && heap[largest] < heap[leftChild]) {
        largest = leftChild;
    }

    if (rightChild < heap.size() && heap[largest] < heap[rightChild]) {
        largest = rightChild;
    }

    if (largest != index) {
        std::swap(heap[index], heap[largest]);
        heapifyDown(largest);
    }
}

void PriorityQueue::push(const Patient& patient) {
    heap.push_back(patient);
    heapifyUp(heap.size() - 1);
}

Patient PriorityQueue::pop() {
    if (isEmpty()) {
        throw std::runtime_error("Queue is empty");
    }

    Patient root = heap[0];
    heap[0] = heap.back();
    heap.pop_back();
    
    if (!isEmpty()) {
        heapifyDown(0);
    }
    
    return root;
}

Patient PriorityQueue::peek() const {
    if (isEmpty()) {
        throw std::runtime_error("Queue is empty");
    }
    return heap[0];
}

bool PriorityQueue::isEmpty() const {
    return heap.empty();
}

int PriorityQueue::size() const {
    return heap.size();
}

const std::vector<Patient>& PriorityQueue::getPatients() const {
    return heap;
}

void PriorityQueue::loadFromFile(const std::string& filename) {
    std::ifstream file(filename);
    if (!file.is_open()) return; // File might not exist yet

    std::stringstream buffer;
    buffer << file.rdbuf();
    std::string content = buffer.str();
    
    std::vector<Patient> patients = JsonUtils::parsePatientList(content);
    heap = patients;
    
    // Re-establish heap property just in case file was tampered or unsorted
    // In a real persistent heap, we might just save the array as is if we trust it
    // But rebuilding is safer
    for (int i = (heap.size() / 2) - 1; i >= 0; i--) {
        heapifyDown(i);
    }
}

void PriorityQueue::saveToFile(const std::string& filename) const {
    std::ofstream file(filename);
    if (!file.is_open()) return;

    file << "[";
    for (size_t i = 0; i < heap.size(); ++i) {
        file << JsonUtils::patientToJson(heap[i]);
        if (i < heap.size() - 1) file << ", ";
    }
    file << "]";
}
