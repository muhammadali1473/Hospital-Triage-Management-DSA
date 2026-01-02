#include <iostream>
#include <string>
#include <vector>
#include "priority_queue.h"
#include "json_utils.h"

void printUsage() {
    std::cout << "Usage: backend <data_file> <command> [args...]\n"
              << "Commands:\n"
              << "  add <name> <age> <severity>\n"
              << "  serve\n"
              << "  list\n"
              << "  stats\n";
}

int main(int argc, char* argv[]) {
    if (argc < 3) {
        printUsage();
        return 1;
    }

    std::string dataFile = argv[1];
    std::string command = argv[2];

    PriorityQueue pq;
    pq.loadFromFile(dataFile);

    if (command == "add") {
        if (argc < 6) {
            std::cout << "{\"error\": \"Missing arguments for add\"}" << std::endl;
            return 1;
        }
        std::string name = argv[3];
        int age = std::stoi(argv[4]);
        int severity = std::stoi(argv[5]);

        Patient p(name, age, severity);
        pq.push(p);
        pq.saveToFile(dataFile);
        
        std::cout << "{\"status\": \"success\", \"message\": \"Patient added\", \"patient\": " << JsonUtils::patientToJson(p) << "}" << std::endl;

    } else if (command == "serve") {
        if (pq.isEmpty()) {
            std::cout << "{\"error\": \"Queue is empty\"}" << std::endl;
            return 0; // Not an error in execution, just empty state
        }
        Patient p = pq.pop();
        pq.saveToFile(dataFile);
        std::cout << "{\"status\": \"success\", \"message\": \"Patient served\", \"patient\": " << JsonUtils::patientToJson(p) << "}" << std::endl;

    } else if (command == "list") {
        std::cout << "[";
        // We need to show the queue in order. The heap vector is not necessarily sorted.
        // So we make a copy and pop everything to show sorted order without modifying the real queue.
        // OR we can just dump the heap vector if we just want to show current state, 
        // but "Priority Queue" usually implies showing in order.
        // Let's show in priority order.
        PriorityQueue tempPq = pq;
        std::vector<Patient> sorted;
        while (!tempPq.isEmpty()) {
            sorted.push_back(tempPq.pop());
        }

        for (size_t i = 0; i < sorted.size(); ++i) {
            std::cout << JsonUtils::patientToJson(sorted[i]);
            if (i < sorted.size() - 1) std::cout << ", ";
        }
        std::cout << "]" << std::endl;

    } else if (command == "stats") {
        int total = pq.size();
        int critical = 0;
        const auto& patients = pq.getPatients();
        for (const auto& p : patients) {
            if (p.severity == 5) critical++;
        }
        
        std::cout << "{"
                  << "\"total_patients\": " << total << ", "
                  << "\"critical_patients\": " << critical
                  << "}" << std::endl;

    } else {
        std::cout << "{\"error\": \"Unknown command\"}" << std::endl;
        return 1;
    }

    return 0;
}
