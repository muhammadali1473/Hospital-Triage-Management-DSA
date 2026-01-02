#ifndef JSON_UTILS_H
#define JSON_UTILS_H

#include <string>
#include <vector>
#include <sstream>
#include <iomanip>
#include "patient.h"

// Very basic JSON helper for this specific project
// We assume the JSON structure is a list of objects: [{"name": "...", ...}, ...]
namespace JsonUtils {

    inline std::string escapeJsonString(const std::string& s) {
        std::ostringstream o;
        for (char c : s) {
            if (c == '"') o << "\\\"";
            else if (c == '\\') o << "\\\\";
            else if (c == '\b') o << "\\b";
            else if (c == '\f') o << "\\f";
            else if (c == '\n') o << "\\n";
            else if (c == '\r') o << "\\r";
            else if (c == '\t') o << "\\t";
            else if ((unsigned char)c < '\x20') o << "\\u" << std::hex << std::setw(4) << std::setfill('0') << (int)c;
            else o << c;
        }
        return o.str();
    }

    inline std::string patientToJson(const Patient& p) {
        std::stringstream ss;
        ss << "{"
           << "\"name\": \"" << escapeJsonString(p.name) << "\", "
           << "\"age\": " << p.age << ", "
           << "\"id\": \"" << p.id << "\", "
           << "\"severity\": " << p.severity << ", "
           << "\"arrivalTime\": " << p.arrivalTime
           << "}";
        return ss.str();
    }

    // This is a naive parser that expects a specific format
    // In a real production app, use nlohmann/json
    inline std::vector<Patient> parsePatientList(const std::string& jsonContent) {
        std::vector<Patient> patients;
        if (jsonContent.empty() || jsonContent == "[]") return patients;

        size_t pos = 0;
        while ((pos = jsonContent.find('{', pos)) != std::string::npos) {
            size_t end = jsonContent.find('}', pos);
            if (end == std::string::npos) break;

            std::string obj = jsonContent.substr(pos, end - pos + 1);
            
            // Extract fields manually
            std::string name;
            int age = 0;
            std::string id;
            int severity = 0;
            time_t arrivalTime = 0;

            auto extractString = [&](std::string key) {
                size_t kPos = obj.find("\"" + key + "\":");
                if (kPos == std::string::npos) return std::string("");
                size_t startQuote = obj.find('"', kPos + key.length() + 3);
                size_t endQuote = obj.find('"', startQuote + 1);
                return obj.substr(startQuote + 1, endQuote - startQuote - 1);
            };

            auto extractInt = [&](std::string key) {
                size_t kPos = obj.find("\"" + key + "\":");
                if (kPos == std::string::npos) return 0;
                size_t valStart = kPos + key.length() + 3;
                // find next comma or closing brace
                size_t comma = obj.find(',', valStart);
                size_t brace = obj.find('}', valStart);
                size_t valEnd = (comma < brace) ? comma : brace;
                return std::stoi(obj.substr(valStart, valEnd - valStart));
            };
             
            auto extractLong = [&](std::string key) {
                size_t kPos = obj.find("\"" + key + "\":");
                if (kPos == std::string::npos) return 0L;
                size_t valStart = kPos + key.length() + 3;
                size_t comma = obj.find(',', valStart);
                size_t brace = obj.find('}', valStart);
                size_t valEnd = (comma < brace) ? comma : brace;
                return std::stol(obj.substr(valStart, valEnd - valStart));
            };

            name = extractString("name");
            id = extractString("id");
            age = extractInt("age");
            severity = extractInt("severity");
            arrivalTime = (time_t)extractLong("arrivalTime");

            patients.emplace_back(name, age, severity, id, arrivalTime);
            pos = end + 1;
        }
        return patients;
    }
}

#endif // JSON_UTILS_H
